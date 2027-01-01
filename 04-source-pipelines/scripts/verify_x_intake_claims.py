#!/usr/bin/env python3
"""Verify quoted spans and numbers against preserved source material."""
from __future__ import annotations
import argparse, json, re, subprocess, sys
from pathlib import Path

from kit_config import OPERATOR, REVIEWER, VAULT

RAW_HEADINGS = (
    "original source text", "author thread", "significant replies", "quoted material", "quoted post",
    "quoted or referenced material", "quoted or reposted material",
    "linked source text", "media transcript", "user response",
    "v3 resolved source", "v4 resolved source", "re-read from x",
    "backlog root capture", "direct x article extraction",
    "twitterapi.io enrichment", "twitterapi root and reference capture",
    "x article capture",
    "automatic external source capture", "automatic author thread capture",
)
RESOLVED_SOURCE_HEADINGS = ("v3 resolved source", "v4 resolved source")
CAPTURE_META_HEADINGS = (
    "v3 resolved source", "v4 resolved source", "re-read from x",
    "direct x article extraction", "twitterapi.io enrichment",
    "twitterapi root and reference capture", "twitterapi.io article capture",
    "automatic external source capture",
)
NON_RAW_CHILD_ALWAYS = re.compile(
    r"^(?:ai|agent|model|bot|visual|video|image|media|gemini|" + re.escape(OPERATOR) + r"'?s)[- ]+"
    r"(?:synth(?:esis)?|media|summary|summaries|description|descriptions|analysis|"
    r"interpretation|notes?|overview|review|commentary|takeaways?|extraction|context|metadata)\b|"
    r"\b(?:gemini\s+(?:media|visual|video|image)?\s*(?:description|analysis|summary|interpretation)|"
    r"enrichment\s+caveat|media\s+on\s+the\s+post|retrieval\s+metadata)\b",
    re.I,
)
NON_RAW_CHILD_SHORT = re.compile(
    r"\b(?:synth(?:esis)?|media|gemini|summary|summaries|description|descriptions|"
    r"analysis|interpretation|caveat|metadata)\b|^ai$",
    re.I,
)
GEMINI_BLOCK_START = re.compile(
    r"^\s*(?:\*\*|__)?(?:(?:visual|video|audio(?:/visual)?|media|image)\s+)?gemini(?:\s+[\d.]+\s+\w+)?\s+analysis(?:\*\*|__)?\s*:|"
    r"^\s*(?:\*\*|__)?visual\s+analysis(?:\*\*|__)?\s*:",
    re.I,
)
GEMINI_ONLY_METHOD = re.compile(r"retrieval method:\s*`?[^\n`]*gemini[^\n`]*analysis", re.I)
RETRIEVAL_META_LINE = re.compile(
    r"^\s*(?:-\s*)?(?:Kind|Source URL|Retrieval method|Retrieval|Retrieved|Provider|"
    r"Referenced post|Quoted post|Author|Posted|Links in the post|"
    r"YouTube search result|Paid X API reads|Captured|Run|Selected because|"
    r"Article ID|Video|Transcript note|Method|Local note|URL|Source)\s*:|^\s*-\s*Read on \d{4}-\d{2}-\d{2}\b",
    re.I,
)


def is_non_raw_child(heading: str) -> bool:
    h = heading.strip()
    if not h:
        return False
    if NON_RAW_CHILD_ALWAYS.search(h):
        return True
    return len(h.split()) <= 5 and bool(NON_RAW_CHILD_SHORT.search(h))
EXEMPT_HEADINGS = ("source information", "relationships", "review scores", "knowledge links",
                   "supporting sources", "connects to", "extraction requirements", "questions for " + REVIEWER.lower(),
                   "learning update", "media references")
SCOPE = ("10 Sources/X/", "20 Knowledge/Ideas/", "40 Projects/")
PLACEHOLDERS = {"", "none", "null", "n/a", "na", "tbd", "todo", "~", "replace_with_stable_source_id"}
LABEL_SYNTH = re.compile(re.escape(OPERATOR) + r"'?s synthesis", re.I)
LABEL_MEDIA = re.compile(re.escape(OPERATOR) + r"'?s description", re.I)
NUM = re.compile(r"(?<![\w.])\$?\d[\d,]*(?:\.\d+)?\s?(?:%|k\b|m\b|mm\b|b\b|bn\b|x\b|million\b|billion\b|thousand\b)?", re.I)
QUOTE = re.compile(r'["\u201c]([^"\u201d\n]{8,})["\u201d]')
EVID = re.compile(r'evidence:\s*["\u201c]([^"\u201d\n]+)["\u201d]', re.I)
WIKI = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
FENCE = "\x60\x60\x60"
OCR_BLOCK = re.compile(r"(Machine-read text from image \(OCR, may contain errors\)|Image text read by OCR)[^\n]*\n\s*\n(\x60{3,})text\n(.*?)\n\2", re.S)
# Idea format from 2026-12-14: literal takeaway in a bold headline with no evidence in it, the example and its
# numbers in plain prose, spans in "## Evidence", and no pipeline or process lines in the note.
IDEA_V2_FROM = "2026-12-14"
PROCESS = re.compile(re.escape(OPERATOR) + r"'?s (synthesis|description)|\bocr\b|machine-read|\bcheck the\b|\bthe root\b|\bstage ?[12]\b|\bmanifest\b|"
                     r"\bthe (screenshot|post|thread|source|capture) (suggests|describes|says|shows)\b|\bevidence:|\bunverified\b|\bcapture[sd]?\b", re.I)


def norm(s: str) -> str:
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    s = re.sub(r"[*_\x60]", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def split_note(text: str):
    text = text.lstrip("\ufeff")
    fm, body = {}, text
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end > 0:
            for ln in text[4:end].splitlines():
                m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", ln)
                if m:
                    fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
            fm["_raw"] = text[4:end]
            body = text[end + 4:]
    return fm, body


def sections(body: str):
    out, cur, fence = [], ["", 0, []], 0
    for ln in body.splitlines():
        fm = re.match(r"^\s*(`{3,})(.*)$", ln)
        if fm:  # CommonMark: a fence closes only on a bare run at least as long as the one that opened it
            n = len(fm.group(1))
            if not fence: fence = n
            elif n >= fence and not fm.group(2).strip(): fence = 0
        m = None if fence else re.match(r"^(#{1,6})\s+(.*?)\s*$", ln)
        if m:
            out.append(cur)
            cur = [m.group(2).lower(), len(m.group(1)), []]
        else:
            cur[2].append(ln)
    out.append(cur)
    return out


def _strip_leading_meta(lines):
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s or RETRIEVAL_META_LINE.match(lines[i]):
            i += 1
            continue
        if i > 0 and lines[i].startswith(("  ", "\t")) and s.startswith("- "):
            i += 1
            continue
        break
    return lines[i:]


def classify(secs, originals=()):
    res, stack = [], []
    resolved_lvl = None
    in_gemini = False
    for h, lvl, lines in secs:
        while stack and stack[-1][0] >= lvl:
            stack.pop()
        if resolved_lvl is not None and lvl and lvl <= resolved_lvl:
            resolved_lvl = None
            in_gemini = False
        parent_kind = stack[-1][1] if stack else None
        kind = None
        if h:
            if (lvl == 2 and h in originals) or any(h.startswith(x) for x in RAW_HEADINGS):
                kind = "raw"
            elif any(h.startswith(x) for x in EXEMPT_HEADINGS):
                kind = "exempt"
            elif LABEL_SYNTH.search(h):
                kind = "synth"
            elif LABEL_MEDIA.search(h):
                kind = "media"
            elif parent_kind == "raw" and is_non_raw_child(h):
                kind = "ai"
        if kind is None and stack:
            kind = parent_kind
        kind = kind or "ai"

        out_lines = list(lines)
        if h and any(h.startswith(x) for x in RESOLVED_SOURCE_HEADINGS):
            resolved_lvl = lvl
            in_gemini = bool(GEMINI_ONLY_METHOD.search("\n".join(out_lines)))
            out_lines = _strip_leading_meta(out_lines)
        elif h and any(h.startswith(x) for x in CAPTURE_META_HEADINGS):
            out_lines = _strip_leading_meta(out_lines)

        if resolved_lvl is not None:
            if in_gemini:
                kind = "ai"
            elif kind == "raw":
                for idx, ln in enumerate(out_lines):
                    if GEMINI_BLOCK_START.match(ln):
                        out_lines = out_lines[:idx]
                        in_gemini = True
                        break
                if in_gemini and not any(ln.strip() for ln in out_lines):
                    kind = "ai"

        if h:
            stack.append((lvl, kind))
        res.append((kind, h, "\n".join(out_lines)))
    return res


class Vault:
    def __init__(self, root: Path):
        self.root = root
        self.idx = {}
        for p in (root / "10 Sources").rglob("*.md"):
            self.idx.setdefault(p.stem.lower(), p)
            m = re.search(r"x-(\d{8,})$", p.stem)
            if m: self.idx.setdefault("x:" + m.group(1), p)
        for p in (root / "20 Knowledge").rglob("*.md"):
            self.idx.setdefault(p.stem.lower(), p)
        self.cache = {}

    def load(self, p: Path):
        if p not in self.cache:
            t = p.read_text(encoding="utf-8-sig", errors="replace")
            fm, body = split_note(t)
            originals = set()
            if fm.get("type") == "source":
                if fm.get("platform", "").lower() == "x":
                    originals.update(("complete referenced x article", "twitterapi.io article capture", "preserved source text"))
                elif fm.get("source_type") == "article":
                    originals.add("preserved source text")
            elif fm.get("type") == "social-media-source" and fm.get("platform") == "youtube":
                originals.add("transcript")
            self.cache[p] = (fm, body, classify(sections(body), originals))
        return self.cache[p]

    def linked(self, text: str):
        found = []
        for m in WIKI.finditer(text):
            t = m.group(1).strip().split("/")[-1].lower()
            if t in self.idx: found.append(self.idx[t])
        for m in re.finditer(r"\bx:(\d{8,})", text):
            if "x:" + m.group(1) in self.idx: found.append(self.idx["x:" + m.group(1)])
        seen, uniq = set(), []
        for p in found:
            if p not in seen: seen.add(p); uniq.append(p)
        return uniq

    def raw_text(self, p: Path) -> str:
        fm, _, cls = self.load(p)
        raw = "\n".join(t for k, h, t in cls if k == "raw")
        # Older YouTube sources keep timestamped transcript lines under Canonical YouTube Transcript.
        if fm.get("type") == "source" and p.relative_to(self.root).parts[0] == "10 Sources":
            for _, heading, text in cls:
                if fm.get("source_type") == "youtube" and heading == "canonical youtube transcript":
                    raw += "\n" + "\n".join(line for line in text.splitlines()
                                            if re.match(r"^\[\d{2}:\d{2}:\d{2}\]", line))
        # Filed sources can keep the original in a same-name sibling. Do not
        # accept arbitrary paths, newsletter summaries or X image transcriptions.
        sidecar = p.with_suffix(".raw-source.md")
        if (fm.get("type") == "source" and fm.get("raw_source_artifact") == sidecar.name
                and sidecar.is_file() and not sidecar.is_symlink()):
            meta, body = split_note(sidecar.read_text(encoding="utf-8-sig"))
            if fm.get("source_type") == "newsletter" and meta.get("type") == "source":
                raw += "\n" + body.partition("\n---\n")[2]
            elif meta.get("type") == "raw_source" and meta.get("source_note") == p.name:
                for heading, level, lines in sections(body):
                    if level == 2 and heading.startswith("article body (plain_text"):
                        raw += "\n" + "\n".join(lines)
        return raw

    def raw_split(self, p: Path):
        """(text, machine-read OCR text) of a source's raw sections."""
        raw = self.raw_text(p); ocr = []
        def grab(m): ocr.append(m.group(3)); return ""
        txt = OCR_BLOCK.sub(grab, raw)
        return txt, "\n".join(ocr)


def strip_links(s: str) -> str:
    s = WIKI.sub(" ", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"\bx[:-]\d{8,}\b", " ", s)
    s = re.sub(r"\d{4}-\d{2}-\d{2}(T[\d:.]+Z?)?", " ", s)
    return s


def numval(tok: str):
    m = re.search(r"\d[\d,]*(?:\.\d+)?", tok)
    return m.group(0).replace(",", "") if m else None


def raw_numbers(corpus: str):
    out = set()
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", corpus):
        v = m.group(0).replace(",", "")
        out.add(v); out.add(v.rstrip("0").rstrip(".") if "." in v else v)
    return out


def span_ok(span: str, corpus_n: str) -> bool:
    frags = [f for f in re.split(r"\u2026|\.\.\.|\[\s*\.\.\.\s*\]", span) if len(norm(f)) >= 3]
    return bool(frags) and all(norm(f) in corpus_n for f in frags)


def check_note(v: Vault, p: Path, coverage_fail: bool):
    fm, body, cls = v.load(p)
    rel = str(p.relative_to(v.root)).replace("\\", "/")
    ntype = fm.get("type", "")
    res = {"note": rel, "failures": [], "warnings": [], "labeled_unverified": [], "stats": {}}
    F = lambda k, t, why: res["failures"].append({"kind": k, "text": t[:300], "why": why})
    W = lambda k, t, why: res["warnings"].append({"kind": k, "text": t[:300], "why": why})
    is_source = ntype == "source" or rel.startswith("10 Sources/")
    if is_source:
        for key in ("author", "published_at", "canonical_url", "captured_at"):
            val = fm.get(key, "").strip()
            if val.lower() in PLACEHOLDERS:
                F("blank_field", f"{key}: {val!r}", 'Unknown values must be written exactly "unknown", never blank or guessed.')
    linked = v.linked(fm.get("_raw", "") + "\n" + "\n".join(t for k, h, t in cls))
    linked = [q for q in linked if q != p]
    own_raw = v.raw_text(p) if is_source else ""
    ocr = ""
    if ntype in ("idea", "source") or is_source:
        parts = [v.raw_split(p)] if is_source else []
        parts += [v.raw_split(q) for q in linked if "10 Sources" in str(q)]
        corpus = "\n".join(a for a, b in parts); ocr = "\n".join(b for a, b in parts)
    else:
        corpus = "\n".join(v.load(q)[1] for q in linked)
    corpus_n, nums, ocr_n = norm(corpus), raw_numbers(corpus + "\n" + ocr), norm(ocr)
    # A rewritten legacy idea keeps its creation date. Apply all modern checks
    # when it has adopted the dedicated evidence section.
    v2 = ntype == "idea" and (fm.get("created", "") >= IDEA_V2_FROM
                              or any(h == "evidence" for _, h, _ in cls))
    ev_spans = []
    if v2:
        evsec = "\n".join(t for k, h, t in cls if h == "evidence")
        ev_spans = [m.group(1) for m in EVID.finditer(evsec)]
        if not ev_spans: F("no_evidence_section", rel, 'A new idea needs a "## Evidence" section with at least one Evidence: "span" line.')
        head = re.search(r"^\*\*(.+?)\*\*\s*$", body, re.M)
        if not head: F("no_headline", rel, "A new idea starts with the literal core takeaway as one bold line.")
        elif re.search(r"evidence:|\[\[|\u201c|\"", head.group(1), re.I): F("evidence_in_headline", head.group(1), "Keep Evidence spans and links out of the bold headline; put them under ## Evidence.")
        for k, h, t in cls:
            if h in ("evidence", "supporting sources", "connects to") or k in ("raw", "exempt"): continue
            for m in PROCESS.finditer(t):
                F("process_line", t[max(0, m.start() - 60): m.end() + 60].strip(), "No pipeline or process lines in an idea note.")
    ev_nums = raw_numbers("\n".join(ev_spans))
    if not corpus.strip():
        W("no_raw_corpus", rel, "No linked source with raw text was found; nothing can be verified.")
    n_claim = n_cov = 0
    for kind, h, text in cls:
        if kind in ("raw", "exempt"): continue
        for para in re.split(r"\n\s*\n", text):
            ptxt = para.strip()
            if not ptxt or ptxt.startswith("#") or ptxt.startswith("---"): continue
            if kind == "media" or LABEL_MEDIA.search(ptxt[:60]):
                res["labeled_unverified"].append({"kind": "media_description", "text": ptxt[:200]}); continue
            if kind == "synth" or LABEL_SYNTH.search(ptxt[:60]):
                continue
            if re.match(r"^[-*\s]*(no|not|none|unknown)\b", ptxt, re.I): continue
            if all(re.match(r"^\s*-\s+(https?://|X Article on)", ln) for ln in ptxt.splitlines() if ln.strip()): continue  # link directory lines
            check = re.split(re.escape(OPERATOR) + r"'?s synthesis\s*:", ptxt, flags=re.I)[0]
            spans = [m.group(1) for m in EVID.finditer(check)]
            quotes = [m.group(1) for m in QUOTE.finditer(EVID.sub(" ", check))]  # evidence spans are checked above; removing them first stops a short span pairing with the next one
            for s in spans + quotes:
                if span_ok(s, corpus_n): continue
                if span_ok(s, ocr_n):
                    line = next((ln for ln in ptxt.splitlines() if norm(s)[:40] in norm(ln)), ptxt)
                    if not re.search(r"machine-read", line, re.I):
                        F("ocr_not_marked", s, 'This span comes only from OCR text of an image; mark it "(machine-read from image)".')
                    continue
                F("unverified_evidence" if s in spans else "unverified_quote", s, "Span not found verbatim in the raw source text of the cited sources.")
            plain = strip_links(EVID.sub(" ", check))
            for m in NUM.finditer(plain):
                tok, val = m.group(0).strip(), numval(m.group(0))
                if val is None: continue
                if re.fullmatch(r"\d{9,}", val): continue  # post, user and media IDs are identifiers, not claims
                if re.fullmatch(r"\d", val) and not re.search(r"[\$%]|[kmb]", tok, re.I): continue
                if re.match(r"^\s*\d+\.\s", ptxt) and ptxt.startswith(tok): continue
                if val not in nums and val.rstrip("0").rstrip(".") not in nums:
                    F("unverified_number", tok + " in: " + ptxt[:120], "Number not found in the raw source text and not in a labeled synthesis passage.")
                elif v2 and h != "evidence" and val not in ev_nums and val.rstrip("0").rstrip(".") not in ev_nums:
                    F("number_not_in_evidence", tok + " in: " + ptxt[:120], "Every number in a new idea must also appear in one of its ## Evidence spans.")
            if len(plain.split()) >= 8 and kind == "ai":
                n_claim += 1
                if spans or (v2 and ev_spans): n_cov += 1
                else:
                    (F if coverage_fail else W)("missing_evidence", ptxt, 'Claim paragraph has no inline Evidence: "verbatim span". Add one or label it operator synthesis:.')
    res["stats"] = {"claim_paragraphs": n_claim, "with_evidence": n_cov, "linked_sources_used": len(linked)}
    return res


def changed_files(root: Path, base: str):
    def git(*args):
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True).stdout.splitlines()
    out = git("diff", "--name-only", "--diff-filter=AM", base + "...HEAD") + git("diff", "--name-only", "--diff-filter=AM", "HEAD") + git("ls-files", "--others", "--exclude-standard")
    pick = [f for f in dict.fromkeys(out) if f.endswith(".md") and f.startswith(SCOPE)
            and (not f.startswith("40 Projects/") or f.endswith("Backlog.md"))]
    return [root / f for f in pick]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("notes", nargs="*")
    ap.add_argument("--vault", default=str(VAULT))
    ap.add_argument("--changed", action="store_true")
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--json"); ap.add_argument("--report")
    ap.add_argument("--no-coverage", action="store_true")
    a = ap.parse_args()
    root = Path(a.vault).resolve()
    files = changed_files(root, a.base) if a.changed else [Path(n) if Path(n).is_absolute() else root / n for n in a.notes]
    if not files:
        print("No notes to check."); return 0 if a.changed else 2
    v = Vault(root)
    results = [check_note(v, f, not a.no_coverage) for f in files if f.exists()]
    nfail = sum(len(r["failures"]) for r in results); nwarn = sum(len(r["warnings"]) for r in results)
    summary = {"notes": len(results), "failures": nfail, "warnings": nwarn,
               "labeled_unverified": sum(len(r["labeled_unverified"]) for r in results)}
    if a.json:
        Path(a.json).write_text(json.dumps({"summary": summary, "results": results}, indent=2), encoding="utf-8")
    lines = ["# X intake verification report", "", f"Notes checked: {summary['notes']}. Failures: {nfail}. Warnings: {nwarn}. Labeled media descriptions (unverifiable by design): {summary['labeled_unverified']}.", ""]
    for r in results:
        if not (r["failures"] or r["warnings"] or r["labeled_unverified"]): continue
        lines.append(f"## {r['note']}")
        for k in ("failures", "warnings"):
            for x in r[k]: lines.append(f"- **{k[:-1].upper()} {x['kind']}**: {x['text']}  \n  _{x['why']}_")
        for x in r["labeled_unverified"]: lines.append(f"- LABELED {x['kind']}: {x['text']}")
        lines.append("")
    rep = "\n".join(lines)
    if a.report: Path(a.report).write_text(rep, encoding="utf-8")
    print(rep if len(rep) < 6000 else rep[:6000] + "\n...(truncated; see --report)")
    print(json.dumps(summary))
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
