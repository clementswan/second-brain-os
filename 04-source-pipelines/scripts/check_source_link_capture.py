#!/usr/bin/env python3
"""Check that source notes captured the content they link to.

For each newsletter or email source, list outbound content links and flag links
with no saved raw text or transcript, and sources with no linked ideas.
Use --include-x to include X sources. Offline and read-only; standard library only.

Usage (from the vault root):
  python3 "99 System/Scripts/check_source_link_capture.py"
  python3 "99 System/Scripts/check_source_link_capture.py" "10 Sources/Articles/issue.md"
  python3 "99 System/Scripts/check_source_link_capture.py" --include-x --summary

Public kit: run check_source_link_capture.py --vault VAULT.
Exit codes: 0 report produced; 1 unresolved flags with --strict; 2 bad usage.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import os
import posixpath
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit

URL = re.compile(r"https?://[^\s<>\"'\x60\[\]{}]+", re.I)
WIKI = re.compile(r"!?\[\[([^\]\n]+)\]\]")
MDLINK = re.compile(r"(!?)\[([^\]\n]*)\]\(\s*(<?https?://[^\s]+)")
MDLOCAL = re.compile(r"(?<!!)\[[^\]\n]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCE = re.compile(r"^\s*(\x60{3,}|~{3,})")
H2 = re.compile(r"^##\s+(.+?)\s*#*\s*$")
H3 = re.compile(r"^(#{3,6})\s+(.+?)\s*$")
CAPTURE_LABEL = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*|__)?(URL|Original URL|Original_url|Requested URL|"
    r"FINAL|Final URL|Final_url|Podcast URL|Podcast_url|Source URL|Article URL|"
    r"Video URL|Canonical URL)(?:\*\*|__)?\s*:(?:\*\*|__)?\s*(.*)$", re.I)

LINKED_SECTIONS = {"linked source text", "linked source text and transcripts",
                   "automatic external source capture"}
TRANSCRIPT_SECTIONS = {"media transcript", "media transcripts", "transcript", "video transcript"}
QUOTED_SECTIONS = {"quoted material", "quoted post", "quoted post capture",
                   "quoted or referenced material", "quoted or reposted material"}
LOG_SECTION = "link capture log"
EDITORIAL = {
    "why it matters", "ideas from this issue", "agent interpretation",
    "proposed reason saved", "potential applications", "risks or disputed claims",
    "relationships", "related", "fits", "capture notes", "re-audit note",
    "unbookmark receipt", "review scores", "learning update", "filing status",
    "capture status", "v3 classification receipt", "v4 classification receipt",
    "v4 machine fallback review receipt", "supporting sources", LOG_SECTION,
}
X_PRIMARY = {"original source text", "author thread", "linked sources",
             "v3 resolved source", "v4 resolved source", "backlog root capture",
             "direct x article extraction", "x article capture"} | QUOTED_SECTIONS
SKIP_KINDS = {"unsubscribe", "tracking", "profile", "promo"}
TRACKING_PARAMS = {"fbclid", "gclid", "mc_cid", "mc_eid", "ref_src", "ref_url",
                   "_hsenc", "_hsmi", "mkt_tok", "si", "igshid"}
EMPTY = {"", "none", "none.", "not present.", "not present", "n/a", "unknown", "-",
         "pending", "pending.", "not captured", "not captured."}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n") or text.startswith("---\r\n"):
        m = re.search(r"(?m)^---\s*$", text[3:])
        if m:
            end = 3 + m.start()
            return text[3:end], text[3 + m.end():].lstrip("\r\n")
    return "", text


def field(fm: str, name: str) -> str:
    m = re.search(r"(?m)^" + re.escape(name) + r"\s*:\s*(.*?)\s*$", fm)
    if not m:
        return ""
    v = m.group(1).strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v


def sections(text: str) -> list[tuple[str, str]]:
    """Split on H2 headings outside fenced code."""
    out: list[tuple[str, list[str]]] = [("", [])]
    fence = None
    for line in text.replace("\r\n", "\n").split("\n"):
        f = FENCE.match(line)
        if f:
            mark = f.group(1)
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence) and not line.strip()[len(mark):].strip():
                fence = None
        h = H2.match(line) if fence is None and not f else None
        if h:
            out.append((h.group(1).strip().lower(), []))
        else:
            out[-1][1].append(line)
    return [(h, "\n".join(lines)) for h, lines in out]


def extract(text: str) -> list[tuple[str, str, bool]]:
    """Return (url, markdown label, is_image) in order."""
    labels: dict[int, tuple[str, bool]] = {}
    for m in MDLINK.finditer(text):
        start = m.start(3)
        if text[start:start + 1] == "<":
            start += 1
        labels[start] = (m.group(2), bool(m.group(1)))
    found = []
    for m in URL.finditer(text):
        u = m.group(0)
        while u:
            last = u[-1]
            if last in ".,;:!?*_\\":
                u = u[:-1]
            elif last == ")" and u.count(")") > u.count("("):
                u = u[:-1]
            else:
                break
        label, image = labels.get(m.start(), ("", False))
        found.append((html.unescape(u), label, image))
    return found


def decode_wrapper(u: str) -> str:
    try:
        p = urlsplit(u)
    except ValueError:
        return u
    host = (p.hostname or "").lower()
    if host == "web.archive.org":
        m = re.match(r"/web/\d+[a-z_]*/(https?://.+)", u.split("web.archive.org", 1)[-1], re.I)
        if m:
            return decode_wrapper(m.group(1))
    if "convertkit" in host or "kit-mail" in host:
        tail = p.path.rstrip("/").split("/")[-1]
        try:
            value = base64.urlsafe_b64decode(tail + "=" * (-len(tail) % 4)).decode("utf-8")
            if re.fullmatch(r"https?://[^\s]+", value):
                return value
            if re.fullmatch(r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?:/[^\s]*)?", value):
                return "https://" + value
        except (ValueError, UnicodeError):
            pass
    return u


def youtube_id(host: str, path: str, query: str) -> str | None:
    if host == "youtu.be":
        return path.strip("/").split("/")[0] or None
    if host == "youtube.com" or host.endswith(".youtube.com") or host == "youtube-nocookie.com":
        if path.rstrip("/") == "/watch":
            return dict(parse_qsl(query)).get("v") or None
        m = re.match(r"/(?:shorts|embed|live|v)/([^/?]+)", path)
        if m:
            return m.group(1)
    return None


def normalize(u: str) -> str:
    u = decode_wrapper(html.unescape(u.strip()))
    try:
        p = urlsplit(u)
        host = (p.hostname or "").lower()
        port = p.port
    except ValueError:
        return u
    if host.startswith("www."):
        host = host[4:]
    if host in ("m.youtube.com", "mobile.twitter.com", "mobile.x.com"):
        host = host.split(".", 1)[1]
    vid = youtube_id(host, p.path, p.query)
    if vid:
        return "youtube:" + vid
    if host in ("x.com", "twitter.com"):
        m = re.search(r"/status(?:es)?/(\d+)", p.path)
        if m:
            return "x:" + m.group(1)
        m = re.search(r"/article/(\d+)", p.path)
        if m:
            return "x:" + m.group(1)
    if port and not ((p.scheme.lower() == "http" and port == 80) or
                     (p.scheme.lower() == "https" and port == 443)):
        host += ":" + str(port)
    path = p.path
    for suffix in ("/",):
        path = path.rstrip(suffix)
    query = []
    for k, v in parse_qsl(p.query, keep_blank_values=True):
        kl = k.lower()
        if kl.startswith("utm_") or kl in TRACKING_PARAMS:
            continue
        query.append((k, v))
    query.sort()
    return host + path + ("?" + urlencode(query) if query else "")


def domain(host: str, *domains: str) -> bool:
    return any(host == d or host.endswith("." + d) for d in domains)


def classify(u: str, label: str, image: bool, own: set[str]) -> str:
    """Return 'content' or the reason this link does not need capture."""
    n = normalize(u)
    if n in own:
        return "self"
    try:
        p = urlsplit(decode_wrapper(u))
        host = (p.hostname or "").lower()
    except ValueError:
        return "content"
    path = unquote(p.path)
    lab = re.sub(r"[*_]", "", label).strip().lower()
    if domain(host, "mail.google.com", "outlook.live.com", "outlook.office.com", "outlook.office365.com"):
        return "self"
    if image or re.search(r"\.(?:png|jpe?g|gif|webp|svg|ico|css|woff2?)(?:$)", path, re.I) \
            or domain(host, "media.beehiiv.com", "pbs.twimg.com", "i.ytimg.com", "img.youtube.com", "pic.x.com", "pic.twitter.com"):
        return "image"
    target = unquote(host + path + "?" + p.query).lower()
    segments = path.lower()
    if re.search(r"(?:unsubscribe|opt[-_]?out|manage[-_]?(?:subscription|preferences)|"
                 r"email[-_]?preferences|/preferences(?:/|$)|/subscribe(?:/|$)|"
                 r"update[-_]profile|profile_center)", segments) \
            or re.match(r"^(unsubscribe|manage (your )?(subscription|preferences)|"
                        r"email preferences|update (your )?preferences|subscribe)$", lab):
        return "unsubscribe"
    if domain(host, "list-manage.com", "list-manage1.com") and re.search(r"profile|unsub", target):
        return "unsubscribe"

    if domain(host, "x.com", "twitter.com"):
        if re.search(r"/(status|statuses|article)/\d+", path):
            return "content"
        if path.startswith(("/intent/", "/share")):
            return "promo"
        return "profile"
    if domain(host, "youtube.com", "youtu.be"):
        if youtube_id(host.removeprefix("www."), path, p.query):
            return "content"
        if re.match(r"^/(@|channel/|c/|user/)", path) or path in ("", "/"):
            return "profile"
        return "content"
    for social, pattern in (
        ("facebook.com", r"/(posts|videos|reel|story|permalink|photo|watch|share/p|share/v)|/groups/[^/]+/(posts|permalink)/"),
        ("instagram.com", r"/(p|reel|reels|tv)/"),
        ("linkedin.com", r"/(posts|pulse)/|/feed/update/"),
        ("threads.net", r"/post/"),
        ("threads.com", r"/post/"),
        ("tiktok.com", r"/video/|/photo/"),
        ("bsky.app", r"/post/"),
    ):
        if domain(host, social):
            if re.search(pattern, path) or (social == "facebook.com" and re.search(r"permalink\.php|story\.php", path)):
                return "content"
            return "profile"

    if re.match(r"^(tracking pixel|tracking link|open tracking)$", lab):
        return "tracking"
    # A tracking wrapper may lead to an article or video. Until its destination
    # is known, keep it as a content link so the missing capture is visible.

    if domain(host, "calendly.com", "buy.stripe.com", "cal.com", "lu.ma", "luma.com",
              "polls.convertkit.com", "polls.kit.com"):
        return "promo"
    if re.match(r"^(share|share this|share this (post|newsletter|issue)|refer a friend|"
                r"invite friends|forward to a friend|book a call|book a demo|"
                r"buy now|shop now|upgrade to paid|become a sponsor|advertise with us|"
                r"sponsored|sponsor)$", lab):
        return "promo"
    if re.match(r"^(view (this )?(email |post |issue )?(in|on) (your )?(browser|web|online)|"
                r"view online|read online|web version)$", lab):
        return "self"
    return "content"


def substantial(text: str) -> bool:
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s or FENCE.match(s) or H3.match(line):
            continue
        if CAPTURE_LABEL.match(line):
            continue
        if re.match(r"(?i)^(STATUS|STATUS_CODE|HTTP|Retrieved|Fetched|Fetched_at)\s*:", s):
            continue
        if re.fullmatch(r"<https?://[^>]+>|https?://\S+", s):
            continue
        lines.append(s)
    value = "\n".join(lines).strip()
    if value.lower() in EMPTY:
        return False
    if re.match(r"(?i)^(capture failed|fetch failed|failed to (fetch|capture)|"
                r"could not (fetch|retrieve|open)|not captured\b|needs_review\b)", value):
        return False
    return bool(re.search(r"\w", value))


class Vault:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.cache: dict[str, str] = {}
        self.sources: list[str] = []
        self.source_dir_files: list[str] = []
        for base, dirs, files in os.walk(self.root / "10 Sources"):
            dirs[:] = sorted(d for d in dirs if not d.startswith("."))
            for f in sorted(files):
                p = Path(base) / f
                rel = p.relative_to(self.root).as_posix()
                self.source_dir_files.append(rel)
                if f.endswith(".md"):
                    self.sources.append(rel)
        self.file_set = set(self.source_dir_files)
        self.fm: dict[str, str] = {}
        self.body: dict[str, str] = {}
        for p in self.sources:
            self.fm[p], self.body[p] = split_frontmatter(self.text(p))
        self.sidecars: dict[str, list[str]] = {}
        self.all_sidecars: set[str] = set()
        for p in self.sources:
            if self.is_sidecar_name(p):
                self.all_sidecars.add(p)
        for p in self.sources:
            if p in self.all_sidecars:
                continue
            stem = p[:-3]
            found = []
            prefix = posixpath.basename(stem) + ".raw-"
            for candidate in self.companions().get(posixpath.dirname(p), []):
                name = posixpath.basename(candidate)
                if name.startswith(prefix) and re.match(r"raw-(source|transcript)", name[len(posixpath.basename(stem)) + 1:]):
                    found.append(candidate)
            artifact = field(self.fm[p], "raw_source_artifact").strip()
            if artifact and artifact.lower() not in ("unknown", "none"):
                if artifact.startswith("[[") and artifact.endswith("]]"):
                    artifact = artifact[2:-2].split("|")[0]
                for candidate in (posixpath.join(posixpath.dirname(p), artifact), artifact):
                    for c in (candidate, candidate + ".md"):
                        c = posixpath.normpath(c).replace("\\", "/")
                        if c.startswith("10 Sources/") and c in self.file_set and c != p:
                            if c not in found:
                                found.append(c)
            self.sidecars[p] = found
            self.all_sidecars.update(found)
        self.captures: dict[str, list[tuple[str, str]]] = defaultdict(list)
        self.redirects: dict[str, dict[str, str]] = defaultdict(dict)
        self.build_captures()
        self.idea_index = self.build_ideas()

    def companions(self) -> dict[str, list[str]]:
        if not hasattr(self, "_companions"):
            self._companions: dict[str, list[str]] = defaultdict(list)
            for f in self.source_dir_files:
                if re.search(r"\.raw-(source|transcript)", posixpath.basename(f)) and \
                        f.endswith((".md", ".txt", ".vtt", ".srt")):
                    self._companions[posixpath.dirname(f)].append(f)
        return self._companions

    @staticmethod
    def is_sidecar_name(p: str) -> bool:
        return bool(re.search(r"\.raw-(source|transcript)", posixpath.basename(p)))

    def text(self, p: str) -> str:
        if p not in self.cache:
            self.cache[p] = read(self.root / p)
        return self.cache[p]

    def kind(self, p: str) -> str:
        st = field(self.fm.get(p, ""), "source_type").lower()
        if st in ("newsletter", "newsletters", "email", "e-mail", "emails"):
            return "mail"
        if st == "x" or (not st and p.startswith("10 Sources/X/")):
            return "x"
        return st

    def own_urls(self, p: str) -> list[str]:
        urls = []
        for k in ("canonical_url", "source_url", "url", "original_url"):
            v = field(self.fm.get(p, ""), k)
            urls.extend(u for u, _, _ in extract(v))
        return urls

    def add_capture(self, key: str, where: str, kind: str) -> None:
        if key:
            item = (where, kind)
            if item not in self.captures[key]:
                self.captures[key].append(item)

    def parse_capture_section(self, p: str, heading: str, body: str) -> None:
        kind = "transcript" if heading in TRANSCRIPT_SECTIONS else "text"
        lines = body.splitlines()
        fence = None
        starts: list[tuple[int, list[str]]] = []
        for i, line in enumerate(lines):
            f = FENCE.match(line)
            if f:
                mark = f.group(1)
                if fence is None:
                    fence = mark
                elif mark[0] == fence[0] and len(mark) >= len(fence):
                    fence = None
                continue
            if fence:
                continue
            keys: list[str] = []
            m = CAPTURE_LABEL.match(line)
            if m:
                keys = [normalize(u) for u, _, _ in extract(m.group(2))[:1]]
            elif heading in QUOTED_SECTIONS and re.match(
                    r"(?i)^\s*(quoted|replied|referenced|post by|parent post|post \d+)", line):
                urls = extract(line)
                keys = [normalize(u) for u, _, _ in urls[:1]]
                for match in re.finditer(r"(?:\bid\s+|\[)x:(\d+)", line, re.I):
                    if "x:" + match.group(1) not in keys:
                        keys.append("x:" + match.group(1))
            elif heading in LINKED_SECTIONS and re.match(r"(?i)^\s*(?:Page\s+https?://|X Article (?:by|code blocks)\b)", line):
                pm = re.match(r"(?i)^\s*Page\s+(https?://\S+?)(?:,\s*fetched\b|\s*$)", line)
                if pm:
                    keys = [normalize(pm.group(1))]
                am = re.search(r"\(x:(\d+)\)", line)
                if am and re.match(r"(?i)^\s*X Article", line):
                    keys.append("x:" + am.group(1))
            elif heading in TRANSCRIPT_SECTIONS and re.match(r"(?i)^\s*(?:YouTube |Podcast |Video |Audio )?transcript for\s+https?://", line):
                # Include the video and, when present, the matching podcast episode.
                head = re.split(r",\s*linked in\b|\.\s*Route:", line, maxsplit=1)[0]
                keys = list(dict.fromkeys(normalize(u) for u, _, _ in extract(head)))
            elif heading == "automatic external source capture" and re.match(r"(?i)^\s*-\s*Source:\s*https?://", line):
                keys = [normalize(u) for u, _, _ in extract(line)[:1]]
            elif heading in LINKED_SECTIONS or heading in TRANSCRIPT_SECTIONS:
                # Legacy first-line form: Article: [title](url), published ...
                if not starts or all(not x.strip() for x in lines[:i]):
                    m2 = re.match(r"(?i)^\s*(article|video|podcast|post|source|transcript)\s*:\s*", line)
                    if m2:
                        keys = [normalize(u) for u, _, _ in extract(line)[:1]]
            if keys:
                starts.append((i, keys))

        # Group repeated metadata lines at the beginning of one capture.
        groups: list[dict] = []
        for i, keys in starts:
            if groups:
                prev = groups[-1]
                between = lines[prev["last"] + 1:i]
                line = lines[i]
                m = CAPTURE_LABEL.match(line)
                if not any(x.strip() and not re.match(r"(?i)^\s*(STATUS|TITLE|STATUS_CODE)\s*:", x)
                           for x in between):
                    # A metadata alias, or the same URL repeated.
                    label = m.group(1).lower().replace("_", " ") if m else ""
                    if label in ("final", "final url", "podcast url", "original url") or \
                            set(keys) == set(prev["keys"]):
                        prev["keys"].extend(k for k in keys if k not in prev["keys"])
                        prev["last"] = i
                        continue
            groups.append({"i": i, "last": i, "keys": list(keys)})

        for j, g in enumerate(groups):
            end = groups[j + 1]["i"] if j + 1 < len(groups) else len(lines)
            chunk = "\n".join(lines[g["last"] + 1:end])
            status = re.search(r"(?mi)^\s*STATUS\s*:\s*(\d{3})\b", chunk[:500])
            if status and int(status.group(1)) >= 400:
                continue
            if substantial(chunk):
                for key in g["keys"]:
                    self.add_capture(key, p + "#" + heading, kind)

    def build_captures(self) -> None:
        for p in self.sources:
            if p in self.all_sidecars:
                continue
            k = self.kind(p)
            fm, body = self.fm[p], self.body[p]
            own = self.own_urls(p)
            secs = sections(body)
            raw_own = []
            transcript_own = False

            for q in [p] + self.sidecars.get(p, []):
                if q == p:
                    qsecs = secs
                    content = body
                else:
                    _, content = split_frontmatter(self.text(q))
                    qsecs = sections(content)
                    if substantial(content):
                        raw_own.append((q, content))
                        if ".raw-transcript" in posixpath.basename(q):
                            transcript_own = True
                for h, b in qsecs:
                    if h in LINKED_SECTIONS or h in TRANSCRIPT_SECTIONS:
                        self.parse_capture_section(q, h, b)
                        if h in TRANSCRIPT_SECTIONS and substantial(b):
                            # A dedicated video source may save its own transcript
                            # without repeating its URL.
                            if not re.search(r"(?mi)^\s*(?:[-*]\s*)?URL\s*:", b):
                                transcript_own = True
                    elif h in QUOTED_SECTIONS:
                        self.parse_capture_section(q, h, b)
                    elif h == "author thread" and k == "x":
                        self.parse_capture_section(q, "quoted material", b)
                    elif h in ("original source text", "v3 resolved source", "v4 resolved source",
                               "backlog root capture", "direct x article extraction", "x article capture"):
                        if substantial(b) and k != "mail":
                            raw_own.append((q + "#" + h, b))
                    if h in ("linked sources", "linked source text", "media transcript"):
                        for line in b.splitlines():
                            if "->" in line or "→" in line:
                                us = extract(line)
                                if len(us) >= 2:
                                    self.redirects[p][normalize(us[0][0])] = us[1][0]

            # A separately filed source counts when this URL is its own canonical
            # identity and the source contains raw text. A mention alone does not.
            if k != "mail":
                for u in own:
                    if not self.video(u):
                        for where, content in raw_own:
                            self.add_capture(normalize(u), where, "text")
                            break
                    if self.video(u):
                        for where, content in raw_own:
                            if ".raw-transcript" in where and substantial(content):
                                self.add_capture(normalize(u), where, "transcript")
                        if transcript_own:
                            for q in [p] + self.sidecars.get(p, []):
                                if ".raw-transcript" in q:
                                    self.add_capture(normalize(u), q, "transcript")
                            for h, b in secs:
                                if h in TRANSCRIPT_SECTIONS and substantial(b) and not re.search(
                                        r"(?mi)^\s*(?:[-*]\s*)?URL\s*:", b):
                                    self.add_capture(normalize(u), p + "#" + h, "transcript")
            elif own:
                raw = [(p + "#" + h, b) for h, b in secs
                       if h == "original source text" and substantial(b)]
                for q in self.sidecars.get(p, []):
                    _, content = split_frontmatter(self.text(q))
                    if substantial(content):
                        raw.append((q, content))
                if raw:
                    for u in own:
                        self.add_capture(normalize(u), raw[0][0], "text")

    @staticmethod
    def video(u: str) -> bool:
        try:
            p = urlsplit(decode_wrapper(u))
            host = (p.hostname or "").lower()
        except ValueError:
            return False
        if youtube_id(host.removeprefix("www."), p.path, p.query):
            return True
        if domain(host, "vimeo.com"):
            return bool(re.match(r"/(?:video/)?\d+", p.path))
        if domain(host, "loom.com"):
            return p.path.startswith(("/share/", "/embed/"))
        if domain(host, "open.spotify.com"):
            return bool(re.search(r"/(episode)/", p.path))
        if domain(host, "podcasts.apple.com"):
            return "i" in dict(parse_qsl(p.query))
        return False

    def build_ideas(self) -> dict[str, set[str]]:
        index: dict[str, set[str]] = defaultdict(set)
        self.ideas: set[str] = set()
        directory = self.root / "20 Knowledge" / "Ideas"
        for base, dirs, files in os.walk(directory):
            for f in files:
                if f.endswith(".md"):
                    self.ideas.add((Path(base) / f).relative_to(self.root).as_posix())
        self.source_basenames: dict[str, list[str]] = defaultdict(list)
        for p in self.file_set:
            self.source_basenames[posixpath.basename(p)].append(p)
        self.idea_basenames: dict[str, list[str]] = defaultdict(list)
        for p in self.ideas:
            self.idea_basenames[posixpath.basename(p)].append(p)

        parent: dict[str, list[str]] = defaultdict(list)
        for p, sides in self.sidecars.items():
            parent[p].append(p)
            for s in sides:
                parent[s].append(p)
        self.parent = parent
        for idea in sorted(self.ideas):
            text = read(self.root / idea)
            for target in self.local_targets(idea, text, self.file_set, self.source_basenames):
                for source in parent.get(target, []):
                    index[source].add(idea)
        return index

    def local_targets(self, origin: str, text: str, valid: set[str],
                      basenames: dict[str, list[str]]) -> set[str]:
        found: set[str] = set()

        def resolve(raw: str, markdown: bool = False) -> None:
            t = raw.replace("\\|", "|").split("|")[0].split("#")[0].strip()
            if not t or re.match(r"^[a-z]+://", t, re.I):
                return
            if markdown:
                t = unquote(t)
            candidates = [t, t + ".md"] if not t.endswith((".md", ".txt", ".vtt", ".srt")) else [t]
            for c in list(candidates):
                candidates.append(posixpath.normpath(posixpath.join(posixpath.dirname(origin), c)))
            for c in candidates:
                c = c.lstrip("/")
                if c in valid:
                    found.add(c)
                    return
            if "/" not in t:
                name = t if t.endswith(".md") else t + ".md"
                matches = basenames.get(name, [])
                if len(matches) == 1:
                    found.add(matches[0])

        for m in WIKI.finditer(text):
            resolve(m.group(1))
        for m in MDLOCAL.finditer(text):
            resolve(m.group(1), True)
        return found

    def linked_ideas(self, p: str) -> list[str]:
        found = set(self.idea_index.get(p, set()))
        for h, b in sections(self.body[p]):
            if h in LINKED_SECTIONS or h in TRANSCRIPT_SECTIONS:
                continue
            found.update(self.local_targets(p, b, self.ideas, self.idea_basenames))
        # Ideas may be listed in source front matter.
        found.update(self.local_targets(p, self.fm[p], self.ideas, self.idea_basenames))
        return sorted(found)

    def check(self, p: str) -> dict:
        k = self.kind(p)
        secs = sections(self.body[p])
        own = {normalize(u) for u in self.own_urls(p)}
        if k == "x":
            ident = field(self.fm[p], "platform_content_id")
            if ident.isdigit():
                own.add("x:" + ident)

        log_skip: dict[str, str] = {}
        log_unreachable: dict[str, str] = {}
        source_only = ""
        for q, qsecs in [(p, secs)] + [
                (s, sections(split_frontmatter(self.text(s))[1])) for s in self.sidecars.get(p, [])]:
            for h, b in qsecs:
                if h != LOG_SECTION:
                    continue
                for line in b.splitlines():
                    m = re.match(r"^\s*[-*]\s*(Skipped|Unreachable|Source only)"
                                 r"(?:\s*\(([^)]*)\))?\s*:\s*(.+)$", line, re.I)
                    if not m:
                        continue
                    action, category, rest = m.group(1).lower(), (m.group(2) or "").lower().strip(), m.group(3).strip()
                    if action == "source only":
                        source_only = rest
                        continue
                    us = extract(rest)
                    if not us:
                        continue
                    u = us[0][0]
                    reason = rest[rest.find(u) + len(u):].strip(" \t>-—–:;,") if u in rest else ""
                    if not reason:
                        # HTML-escaped URL: use text after a separator.
                        parts = re.split(r"\s+[—–-]\s+", rest, maxsplit=1)
                        reason = parts[1].strip() if len(parts) > 1 else ""
                    key = normalize(u)
                    if action == "skipped" and category in SKIP_KINDS and reason:
                        log_skip[key] = category
                    elif action == "unreachable" and reason:
                        log_unreachable[key] = reason

        inputs: list[str] = []
        for h, b in secs:
            if h in LINKED_SECTIONS or h in TRANSCRIPT_SECTIONS or h in EDITORIAL:
                continue
            if h.startswith("questions for "):
                continue
            if k == "x":
                if h in X_PRIMARY or h.startswith("re-read from x"):
                    inputs.append(b)
            else:
                inputs.append(b)
        for s in self.sidecars.get(p, []):
            _, content = split_frontmatter(self.text(s))
            for h, b in sections(content):
                if h in LINKED_SECTIONS or h in TRANSCRIPT_SECTIONS or h == LOG_SECTION:
                    continue
                inputs.append(b)

        links: dict[str, dict] = {}
        for text in inputs:
            for original, label, image in extract(text):
                u = decode_wrapper(original)
                seen_redirects = set()
                while normalize(u) in self.redirects.get(p, {}) and normalize(u) not in seen_redirects:
                    seen_redirects.add(normalize(u))
                    dest = self.redirects[p][normalize(u)]
                    if normalize(dest) == normalize(u):
                        break
                    u = decode_wrapper(dest)
                key = normalize(u)
                category = classify(u, label, image, own)
                if key in log_skip:
                    category = log_skip[key]
                if key in links:
                    # Duplicate occurrences: prefer a content interpretation unless
                    # the operator explicitly logged a skip.
                    if links[key]["category"] != "content" and category == "content" and key not in log_skip:
                        links[key]["category"] = "content"
                    continue
                links[key] = {"url": u, "normalized": key, "category": category}

        content_links = []
        skipped = []
        for key, item in links.items():
            category = item["category"]
            if category != "content":
                skipped.append({"url": item["url"], "reason": category})
                continue
            clean = []
            for where, kind in self.captures.get(key, []):
                if where == p or where in self.sidecars.get(p, []):
                    continue
                clean.append((where, kind))
            if self.video(item["url"]):
                clean = [m for m in clean if m[1] == "transcript"]
            result = {"url": item["url"]}
            if clean:
                result.update(status="captured", captured_in=clean[0][0])
            elif key in log_unreachable:
                result.update(status="unreachable", reason=log_unreachable[key])
            else:
                result.update(status="missing")
            content_links.append(result)

        ideas = self.linked_ideas(p)
        flags = []
        if any(x["status"] == "missing" for x in content_links):
            flags.append("uncaptured_links")
        if not ideas and not source_only:
            flags.append("no_linked_ideas")
        return {
            "source": p, "kind": k, "content_links": content_links,
            "skipped_links": skipped, "ideas": ideas,
            "source_only_reason": source_only or None, "flags": flags,
        }

    def select(self, paths: list[str], include_x: bool) -> list[str]:
        if paths:
            selected = []
            for raw in paths:
                path = Path(raw)
                absolute = path.resolve() if path.is_absolute() else (Path.cwd() / path).resolve()
                if not absolute.exists() and not path.is_absolute():
                    absolute = (self.root / path).resolve()
                try:
                    rel = absolute.relative_to(self.root).as_posix()
                except ValueError:
                    raise ValueError(f"path is outside the vault: {raw}")
                if rel not in self.fm:
                    raise ValueError(f"not a source note under 10 Sources: {raw}")
                if rel in self.all_sidecars:
                    parents = [p for p in self.parent[rel] if p != rel]
                    if len(parents) != 1:
                        raise ValueError(f"sidecar has no unique source note: {raw}")
                    rel = parents[0]
                if self.kind(rel) not in ("mail", "x"):
                    raise ValueError(f"not a newsletter, email or X source: {raw}")
                if rel not in selected:
                    selected.append(rel)
            return selected
        return [p for p in self.sources if p not in self.all_sidecars and
                (self.kind(p) == "mail" or (include_x and self.kind(p) == "x"))]


def summarize(results: list[dict]) -> dict:
    links = Counter(x["status"] for r in results for x in r["content_links"])
    return {
        "sources_checked": len(results),
        "sources_flagged": sum(bool(r["flags"]) for r in results),
        "sources_with_uncaptured_links": sum("uncaptured_links" in r["flags"] for r in results),
        "sources_with_no_linked_ideas": sum("no_linked_ideas" in r["flags"] for r in results),
        "sources_marked_source_only": sum(bool(r["source_only_reason"]) and not r["ideas"] for r in results),
        "content_links": sum(links.values()),
        "captured_links": links["captured"],
        "uncaptured_links": links["missing"],
        "recorded_unreachable_links": links["unreachable"],
        "skipped_links": sum(len(r["skipped_links"]) for r in results),
    }


def default_vault() -> Path:
    cwd = Path.cwd()
    if (cwd / "10 Sources").is_dir():
        return cwd
    here = Path(__file__).resolve()
    if len(here.parents) > 2 and (here.parents[2] / "10 Sources").is_dir():
        return here.parents[2]
    return cwd


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sources", nargs="*", help="specific newsletter/email notes; explicit X notes are also checked")
    parser.add_argument("--vault", type=Path, help="vault root (default: current directory or this script's vault)")
    parser.add_argument("--include-x", action="store_true", help="also check X sources")
    parser.add_argument("--json", action="store_true", help="print a JSON report")
    parser.add_argument("--summary", action="store_true", help="print only totals")
    parser.add_argument("--flagged-only", action="store_true", help="print only sources with unresolved flags")
    parser.add_argument("--strict", action="store_true", help="exit 1 when unresolved flags remain")
    args = parser.parse_args(argv)
    root = (args.vault or default_vault()).resolve()
    try:
        if not (root / "10 Sources").is_dir():
            raise ValueError(f"no '10 Sources' directory in {root}")
        vault = Vault(root)
        selected = vault.select(args.sources, args.include_x)
        results = [vault.check(p) for p in selected]
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    summary = summarize(results)
    if args.json:
        shown = [r for r in results if r["flags"]] if args.flagged_only else results
        data = {"summary": summary}
        if not args.summary:
            data["sources"] = shown
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        if not args.summary:
            for r in results:
                if args.flagged_only and not r["flags"]:
                    continue
                status = "FLAG (" + ", ".join(r["flags"]) + ")" if r["flags"] else "OK"
                print(f"{status} {r['source']}")
                for item in r["content_links"]:
                    extra = ""
                    if item["status"] == "captured":
                        extra = " -> " + item["captured_in"]
                    elif item["status"] == "unreachable":
                        extra = " — " + item["reason"]
                    label = {"missing": "UNCAPTURED", "captured": "captured", "unreachable": "unreachable"}[item["status"]]
                    print(f"  {label}: {item['url']}{extra}")
                for item in r["skipped_links"]:
                    print(f"  skipped ({item['reason']}): {item['url']}")
                suffix = f"; source only: {r['source_only_reason']}" if r["source_only_reason"] else ""
                print(f"  linked ideas: {len(r['ideas'])}{suffix}")
        print("Summary: " + ", ".join(f"{k.replace('_', ' ')}={v}" for k, v in summary.items()))
    return 1 if args.strict and summary["sources_flagged"] else 0


if __name__ == "__main__":
    sys.exit(main())
