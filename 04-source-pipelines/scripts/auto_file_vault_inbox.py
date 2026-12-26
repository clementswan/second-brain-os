#!/usr/bin/env python3
"""File routine sources and configured build logs. Hold uncertain drops."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys

from kit_config import CONFIG, VAULT, today as local_date

DEFAULT_INBOX = pathlib.Path(CONFIG.get("inbox_path", "/vault-inbox/"))
DEFAULT_VAULT = VAULT
BUILD_LOG = "99 System/Agent Context/Build Log/Build Log.md"
EXTERNAL_RUNTIME = "99 System/Agent Context/External Runtime/"
SOURCES_ROOT = "10 Sources/Other"

BUILD_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2}) - (.+?) - Build (B\d{3,}) (.+?)(?: \(\d+\))?\.md$")
DROP_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2}) - (.+?) - (.+?)\.md$")
JUDGMENT_TYPES = {"idea", "person", "continuity"}

# project (front matter) -> (Build Log project label, project Log.md or None)
PROJECTS = CONFIG.get("projects", {})
BOT_LABELS = CONFIG.get("bot_labels", {})

SECRET_PATTERNS = [
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("API key", re.compile(r"\b(?:sk|rk)-[A-Za-z0-9_-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{20,}")),
    ("password or secret value", re.compile(
        r"(?i)\b(?:password|passwd|pwd|secret|token|api[_-]?key|access[_-]?key)\b\s*[:=]\s*['\"]?([^\s'\"]{8,})")),
]
PLACEHOLDER = re.compile(r"(?i)^(?:none|null|unknown|<.+>|\[.+\]|\*+|x+|redacted|placeholder|your[_-].*|\$\{?.+)$")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def secret_hits(text: str) -> list[str]:
    hits = []
    for label, pat in SECRET_PATTERNS:
        for m in pat.finditer(text):
            if label == "password or secret value" and PLACEHOLDER.match(m.group(1)):
                continue
            hits.append(label)
            break
    return hits


def parse_front_matter(text: str):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    meta = {}
    for line in text[3:end].splitlines():
        line = line.split(" #", 1)[0].rstrip()
        if ":" in line and not line.startswith((" ", "\t", "-")):
            k, v = line.split(":", 1)
            meta[k.strip().lower()] = v.strip().strip('"')
    body = text[end + 4:]
    return meta, body


def pending(inbox: pathlib.Path):
    return sorted(p for p in inbox.glob("*.md") if p.is_file() and not p.name.startswith("."))


def filed_index(inbox: pathlib.Path):
    """name -> set of content hashes already filed."""
    idx = {}
    root = inbox / ".filed"
    if root.is_dir():
        for p in root.rglob("*.md"):
            base = re.sub(r" \(\d+\)(?=\.md$)", "", p.name)
            idx.setdefault(base, set()).add(sha(p.read_bytes()))
    return idx


# ---------------------------------------------------------------- build logs
def parse_build(path: pathlib.Path, text: str, meta: dict):
    m = BUILD_NAME.match(path.name)
    if not m:
        return None, "not a build log file name"
    bid = m.group(3)
    src = meta.get("source", "")
    sm = re.search(r"build-log\.csv\s+(B\d+)", src)
    if not sm or sm.group(1) != bid:
        return None, "source is not build-log.csv " + bid
    head = re.search(r"^Build " + bid + r": (.+)$", text, re.M)
    hm = re.search(r"^- Harness and model: (.*)$", text, re.M)
    est = re.search(r"^- Estimate: (.*?); actual: (.*?); variance: (.*?)\s*$", text, re.M)
    out = re.search(r"^- Outcome: (.*?); PR: (.*?);", text, re.M)
    if not (head and hm and est and out):
        return None, "build log fields missing or in an unknown layout"
    parts = [p.strip() for p in hm.group(1).split(",")]
    harness = parts[0]
    model = parts[1] if len(parts) > 1 else ""
    effort = parts[2] if len(parts) > 2 else ""
    effort = re.sub(r"\s+effort$", "", effort)
    model_effort = model if effort in ("", "n/a") else f"{model} ({effort})"
    bot = meta.get("from") or m.group(2)
    bot = BOT_LABELS.get(bot.lower(), bot)
    project_raw = meta.get("project", "")
    proj = PROJECTS.get(project_raw.lower())
    if proj is None:
        return None, f"unknown project '{project_raw}'"

    def clean(v):
        v = v.strip()
        return "" if v.lower() in ("none", "n/a", "") else v

    est_v = clean(est.group(1).replace(" min", ""))
    act_v = clean(est.group(2).replace(" min", ""))
    var_v = est.group(3).strip()
    if var_v.lower() in ("n/a%", "n/a", ""):
        var_v = "0%" if (est_v and act_v and est_v == act_v) else ""
        if est_v and act_v:
            try:
                var_v = f"{round((float(act_v) - float(est_v)) / float(est_v) * 100)}%"
            except (ValueError, ZeroDivisionError):
                var_v = ""
    pr = clean(out.group(2))
    url = re.search(r"/pull/(\d+)", pr)
    if url:
        pr = url.group(1)
    pr = f"#{pr.lstrip('#')}" if pr else ""
    title = head.group(1).strip().replace("|", "\\|")
    cells = [meta.get("date", m.group(1)), bid, bot, proj[0], title, harness, model_effort,
             est_v, act_v, var_v, out.group(1).strip(), pr]
    return {"id": bid, "cells": cells, "project_log": proj[1], "bot": bot,
            "date": cells[0], "title": title, "pr": pr, "outcome": cells[10]}, None


def row_text(cells):
    return "| " + " | ".join(cells) + " |"


def read_build_rows(text):
    rows = {}
    for i, line in enumerate(text.splitlines()):
        m = re.match(r"^\| \d{4}-\d\d-\d\d \| (B\d+) \|", line)
        if m:
            rows[m.group(1)] = (i, [c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def short(title, n=90):
    # Cut at 90 characters, as in the Dec 15 manual filing, and drop a trailing space or comma.
    return title if len(title) <= n else title[:n].rstrip(" ,")


def join_ids(ids):
    if len(ids) == 1:
        return ids[0]
    return ", ".join(ids[:-1]) + " and " + ids[-1]


# ---------------------------------------------------------------- sources
def source_destination(vault: pathlib.Path, name: str, meta: dict):
    m = DROP_NAME.match(name)
    if not m:
        return None, "file name is not 'YYYY-MM-DD - sender - title.md'"
    project = meta.get("project", "").strip()
    folder = SOURCES_ROOT
    if project:
        for sub in sorted((vault / SOURCES_ROOT).glob("*")):
            if sub.is_dir() and sub.name.lower() == project.lower():
                folder = f"{SOURCES_ROOT}/{sub.name}"
                break
    return f"{folder}/{name}", None


# ---------------------------------------------------------------- git helpers
def git(vault, *args, check=True, env=None):
    r = subprocess.run(["git", "-C", str(vault), *args], capture_output=True, text=True, env=env)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r


def pull(vault):
    token = os.environ.get(CONFIG.get("git_token_env", "VAULT_GIT_TOKEN"))
    cmd = ["git", "-C", str(vault), "-c", "http.version=HTTP/1.1"]
    if token:
        import base64
        h = "AUTHORIZATION: basic " + base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env = dict(os.environ, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.extraheader", GIT_CONFIG_VALUE_0=h)
    r = subprocess.run(cmd + ["pull", "--ff-only"], capture_output=True, text=True, env=env if token else None)
    return r.returncode == 0, (r.stdout + r.stderr).replace(token or "\0", "[redacted]")


def push(vault):
    token = os.environ.get(CONFIG.get("git_token_env", "VAULT_GIT_TOKEN"))
    cmd = ["git", "-C", str(vault), "-c", "http.version=HTTP/1.1"]
    if token:
        import base64
        h = "AUTHORIZATION: basic " + base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env = dict(os.environ, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.extraheader", GIT_CONFIG_VALUE_0=h)
    r = subprocess.run(cmd + ["push"], capture_output=True, text=True, env=env if token else None)
    return r.returncode == 0, (r.stdout + r.stderr).replace(token or "\0", "[redacted]")


# ---------------------------------------------------------------- main logic
def plan(inbox: pathlib.Path, vault: pathlib.Path, today: str | None = None):
    today = today or local_date().isoformat()
    result = {"filed": [], "updated": [], "already": [], "judgment": [], "held": []}
    done = filed_index(inbox)
    build_log_path = vault / BUILD_LOG
    build_text = build_log_path.read_text(encoding="utf-8") if build_log_path.exists() else "# Build Log\n\n| Date | ID | Agent | Project | Title | Harness | Model | Estimate | Actual | Difference | Outcome | PR |\n" + "|---" * 12 + "|\n"
    rows = read_build_rows(build_text)
    builds = []  # parsed build drops in time order
    writes = {}  # vault rel path -> new text
    copies = []  # (drop, dest rel)
    moves = []   # drops to move to .filed

    drops = pending(inbox)
    drops.sort(key=lambda p: (p.stat().st_mtime, p.name))
    for p in drops:
        raw = p.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        base = re.sub(r" \(\d+\)(?=\.md$)", "", p.name)
        hits = secret_hits(text)
        if hits:
            result["held"].append((p.name, "token-like string found (" + ", ".join(hits) + ")"))
            continue
        if base in done and sha(raw) in done[base]:
            result["already"].append((p.name, "same drop already in .filed"))
            moves.append(p)
            continue
        meta, _ = parse_front_matter(text)
        if meta is None:
            result["judgment"].append((p.name, "no standard front matter"))
            continue
        typ = meta.get("type", "").lower()
        if typ in JUDGMENT_TYPES:
            result["judgment"].append((p.name, f"type {typ}"))
            continue
        if BUILD_NAME.match(p.name) and typ == "work-log":
            b, why = parse_build(p, text, meta)
            if b is None:
                result["judgment"].append((p.name, why))
                continue
            b["path"] = p
            builds.append(b)
            continue
        if typ == "source":
            if meta.get("people") or meta.get("target") or meta.get("file_in"):
                result["judgment"].append((p.name, "source with people, target or relationship context"))
                continue
            dest, why = source_destination(vault, p.name, meta)
            if dest is None:
                result["judgment"].append((p.name, why))
                continue
            if dest.startswith(EXTERNAL_RUNTIME):
                result["judgment"].append((p.name, "destination is External Runtime"))
                continue
            existing = [q for q in (vault / "10 Sources").rglob(p.name)]
            target = vault / dest
            if target.exists() or existing:
                same = any(sha(q.read_bytes()) == sha(raw) for q in existing + ([target] if target.exists() else []))
                if same:
                    result["already"].append((p.name, "source already in the vault"))
                    moves.append(p)
                else:
                    result["judgment"].append((p.name, "a source with this name already exists with different text"))
                continue
            copies.append((p, dest))
            result["filed"].append((p.name, dest))
            moves.append(p)
            continue
        result["judgment"].append((p.name, f"type {typ or 'missing'} is not a routine build log or plain source"))

    # apply builds in time order
    lines = build_text.splitlines()
    log_lines = {}   # project log -> list of new lines
    changed_rows = False
    new_rows = []
    groups = {}      # (project_log, date, bot) -> list of builds
    updates = {}     # (project_log, date) -> list of (id, pr, outcome)
    for b in builds:
        bid = b["id"]
        current = rows.get(bid)
        pending_new = next((r for r in new_rows if r[1] == bid), None)
        if current is None and pending_new is None:
            new_rows.append(b["cells"])
            rows[bid] = (None, b["cells"])
            changed_rows = True
            result["filed"].append((b["path"].name, f"{BUILD_LOG} row {bid}"))
            moves.append(b["path"])
            if b["project_log"]:
                groups.setdefault((b["project_log"], b["date"], b["bot"]), []).append(b)
            continue
        old = current[1] if current is not None else pending_new
        if old == b["cells"]:
            result["already"].append((b["path"].name, f"{bid} already in the Build Log"))
            moves.append(b["path"])
            continue
        diff_cols = [i for i in range(min(len(old), len(b["cells"]))) if old[i] != b["cells"][i]]
        if diff_cols == [10] and len(old) == len(b["cells"]) and old[10] == "merged" and b["cells"][10] != "merged":
            # An older copy of a build that is already logged as merged: stale, never downgrade.
            result["already"].append((b["path"].name, f"{bid} already in the Build Log as merged (older copy)"))
            moves.append(b["path"])
            continue
        if diff_cols == [10] and len(old) == len(b["cells"]):
            new = list(b["cells"])
            if current is not None and current[0] is not None:
                lines[current[0]] = row_text(new)
            else:
                pending_new[:] = new
            rows[bid] = (current[0] if current is not None else None, new)
            changed_rows = True
            result["updated"].append((b["path"].name, f"{bid} outcome {old[10]} -> {new[10]}"))
            moves.append(b["path"])
            if b["project_log"]:
                updates.setdefault((b["project_log"], b["date"]), []).append((bid, b["pr"], new[10]))
            continue
        result["judgment"].append((b["path"].name, f"{bid} already in the Build Log with different details"))

    if changed_rows:
        # rebuild table: keep existing lines, insert new rows in id order
        out = list(lines)
        for cells in sorted(new_rows, key=lambda c: c[1]):
            idx = None
            last_row = None
            for i, line in enumerate(out):
                m = re.match(r"^\| \d{4}-\d\d-\d\d \| (B\d+) \|", line)
                if m:
                    last_row = i
                    if m.group(1) > cells[1] and idx is None:
                        idx = i
            if idx is None:
                idx = (last_row + 1) if last_row is not None else len(out)
            out.insert(idx, row_text(cells))
        text = "\n".join(out) + ("\n" if build_text.endswith("\n") else "")
        dates = [c[0] for c in new_rows] + [u[0][1] for u in updates.items()]
        text = bump_updated(text, today)
        writes[BUILD_LOG] = text

    link = "[Build Log](../../99%20System/Agent%20Context/Build%20Log/Build%20Log.md)"
    for (plog, date, bot), bs in groups.items():
        bs = sorted(bs, key=lambda b: b["id"])
        items = []
        for b in bs:
            pr = f", PR {b['pr']}" if b["pr"] else ""
            merged = ", merged" if b["outcome"] == "merged" else ""
            items.append(f"{b['id']} ({short(b['title'])}{pr}{merged})")
        log_lines.setdefault(plog, []).append(
            (date, f"- {date}: Builds {', '.join(items)} logged ({bot}); see {link}"))
    for (plog, date), us in updates.items():
        us = sorted(us)
        parts = [f"{bid} (PR {pr})" if pr else bid for bid, pr, _ in us]
        outcomes = sorted({o for _, _, o in us})
        log_lines.setdefault(plog, []).append(
            (date, f"- {date}: {join_ids(parts)} now {'/'.join(outcomes)}; see {link}"))

    for plog, entries in log_lines.items():
        path = vault / plog
        if not path.exists():
            continue
        text = writes.get(plog, path.read_text(encoding="utf-8"))
        existing = set(text.splitlines())
        add = [line for _, line in sorted(entries, key=lambda e: e[0]) if line not in existing]
        if not add:
            continue
        text = text.rstrip("\n") + "\n" + "\n".join(add) + "\n"
        text = bump_updated(text, today)
        writes[plog] = text

    return result, writes, copies, moves


def bump_updated(text, date):
    if not date or not text.startswith("---"):
        return text
    end = text.find("\n---", 3)
    head = text[:end]
    m = re.search(r"^updated: (\d{4}-\d\d-\d\d)$", head, re.M)
    if m and m.group(1) < date:
        head = head[:m.start()] + f"updated: {date}" + head[m.end():]
    return head + text[end:]


def move_to_filed(inbox: pathlib.Path, p: pathlib.Path):
    dest_dir = inbox / ".filed" / local_date().strftime("%Y-%m")
    dest_dir.mkdir(parents=True, exist_ok=True)
    target = dest_dir / p.name
    n = 1
    while target.exists():
        target = dest_dir / f"{p.stem} ({n}){p.suffix}"
        n += 1
    shutil.move(str(p), str(target))


def summary(result, dry):
    out = [f"Automatic intake summary{' (dry run, nothing written)' if dry else ''}"]
    for key, label in (("filed", "Filed"), ("updated", "Updated"), ("already", "Already filed (skipped)"),
                       ("judgment", "Needs judgment (left in inbox for the reviewer)"), ("held", "Held (left in inbox)")):
        items = result[key]
        out.append(f"{label}: {len(items)}")
        for name, why in items:
            out.append(f"  - {name} -> {why}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inbox", default=str(DEFAULT_INBOX))
    ap.add_argument("--vault", default=str(DEFAULT_VAULT))
    ap.add_argument("--dry-run", action="store_true", help="show what would happen; write nothing")
    ap.add_argument("--no-pull", action="store_true", help="skip git pull (tests on local copies only)")
    ap.add_argument("--commit", action="store_true", help="commit the filed changes")
    ap.add_argument("--push", action="store_true", help="push after committing (implies --commit)")
    a = ap.parse_args(argv)
    inbox, vault = pathlib.Path(a.inbox), pathlib.Path(a.vault)
    if not vault.is_dir() or vault.resolve().is_relative_to(inbox.resolve()) or inbox.resolve().is_relative_to(vault.resolve()):
        raise SystemExit("Use a separate inbox and an existing vault")
    if not inbox.is_dir():
        print(f"inbox not found: {inbox}", file=sys.stderr)
        return 2

    if not a.dry_run and not a.no_pull and (vault / ".git").exists():
        ok, msg = pull(vault)
        if not ok:
            print("Pull failed; stopping before any change.\n" + msg, file=sys.stderr)
            return 3

    result, writes, copies, moves = plan(inbox, vault)
    print(summary(result, a.dry_run))
    if a.dry_run:
        return 0

    changed = []
    for rel, text in writes.items():
        if rel.startswith(EXTERNAL_RUNTIME):
            raise RuntimeError("refusing to write External Runtime")
        (vault / rel).parent.mkdir(parents=True, exist_ok=True)
        (vault / rel).write_text(text, encoding="utf-8")
        changed.append(rel)
    for p, dest in copies:
        if dest.startswith(EXTERNAL_RUNTIME):
            raise RuntimeError("refusing to write External Runtime")
        (vault / dest).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, vault / dest)
        changed.append(dest)

    if changed and (a.commit or a.push):
        if not a.no_pull:
            ok, msg = pull(vault)
            if not ok:
                print("Pull before commit failed; stopping.\n" + msg, file=sys.stderr)
                return 3
        git(vault, "add", "--", *changed)
        n_filed = len(result["filed"])
        git(vault, "commit", "-m", f"{CONFIG.get('operator', 'Vault Keeper')}: auto-file {n_filed} routine vault-inbox drops (auto_file_vault_inbox.py)",
            "--", *changed)
        chk = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("check-filenames")), str(vault.resolve())],
                             capture_output=True, text=True, cwd=vault)
        if chk.returncode != 0:
            print("check-filenames failed; not pushing.\n" + chk.stdout + chk.stderr, file=sys.stderr)
            return 4
        if a.push:
            ok, msg = push(vault)
            if not ok:
                print("Push failed; stopping.\n" + msg, file=sys.stderr)
                return 5
    for p in moves:
        if p.exists():
            move_to_filed(inbox, p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
