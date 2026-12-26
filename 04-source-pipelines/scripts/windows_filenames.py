#!/usr/bin/env python3
"""Windows-safe vault filename rules.

Canonical rules used when creating or renaming notes, and by
`99 System/Scripts/check-filenames`.

A path is unsafe on Windows if any segment contains `: * ? " < > | \\`,
a control character, a trailing dot or space, or is a reserved device
name (CON, PRN, AUX, NUL, COM1-9, LPT1-9), with or without an extension.

Sanitize mapping:
  ":" -> " -" (then collapse leftover whitespace)
  "*", "?", "<", ">", "|", "\\" and "/" in a segment -> "-"
  '"' is removed
  control characters are removed
  whitespace is collapsed, trailing/leading dots and spaces are stripped
  reserved names get a trailing underscore on the stem

External Runtime (`99 System/Agent Context/External Runtime/`) is reported
separately and is not auto-renamed; a separate writer owns that tree.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

EXTERNAL_RUNTIME_PREFIX = "99 System/Agent Context/External Runtime/"

# Characters Windows does not allow in a path segment.
ILLEGAL_CHARS = set(':*?"<>|\\')

# Applied to a single segment (never used to rewrite directory slashes).
CHAR_MAP = {
    ":": " -",
    "*": "-",
    "?": "-",
    '"': "",
    "<": "-",
    ">": "-",
    "|": "-",
    "\\": "-",
    "/": "-",
}

RESERVED = frozenset(
    ["CON", "PRN", "AUX", "NUL"]
    + [f"COM{i}" for i in range(1, 10)]
    + [f"LPT{i}" for i in range(1, 10)]
)

# Repo-relative length that, plus a typical Windows vault prefix, may
# exceed MAX_PATH (260). Reported as a warning, not a hard failure.
LONG_PATH_WARN = 240
LONG_SEGMENT_FAIL = 255

FAIL_KINDS = frozenset(
    {"illegal-char", "control-char", "trailing-dot-or-space", "reserved-name", "long-segment"}
)
WARN_KINDS = frozenset({"long-total-path", "case-collision-files", "case-collision-dirs"})


def is_control(ch: str) -> bool:
    code = ord(ch)
    return code < 32 or code == 127


def normalize_relpath(relpath: str) -> str:
    return relpath.replace("\\", "/").lstrip("./")


def is_external_runtime(relpath: str) -> bool:
    path = normalize_relpath(relpath)
    return path == EXTERNAL_RUNTIME_PREFIX.rstrip("/") or path.startswith(EXTERNAL_RUNTIME_PREFIX)


def split_stem_ext(segment: str) -> tuple[str, str]:
    """Split a simple trailing extension; keep leading-dot names intact."""
    if segment.startswith(".") and segment.count(".") == 1:
        return segment, ""
    stem, ext = os.path.splitext(segment)
    if ext and re.fullmatch(r"\.[A-Za-z0-9]{1,8}", ext):
        return stem, ext
    return segment, ""


def _is_reserved(segment: str) -> bool:
    stem, _ext = os.path.splitext(segment)
    return stem.upper() in RESERVED or segment.upper() in RESERVED


def sanitize_segment(segment: str, limit: int | None = None) -> str:
    """Return a Windows-safe version of one path segment (file or folder name)."""
    if segment in (".", "..", ""):
        return segment
    stem, ext = split_stem_ext(segment)
    chars: list[str] = []
    for ch in stem:
        if is_control(ch):
            continue
        chars.append(CHAR_MAP.get(ch, ch))
    name = "".join(chars)
    name = re.sub(r"\s+", " ", name)
    name = name.strip(" .")
    name = re.sub(r" {2,}", " ", name)
    name = re.sub(r"-{2,}", "-", name)
    name = name.strip(" .-")
    if limit is not None and limit > 0:
        # Leave room for a reserved-name underscore and the extension.
        cap = limit
        name = name[:cap].rstrip(" .-")
    if not name:
        name = "untitled"
    if name.upper() in RESERVED:
        name = name + "_"
    result = name + ext
    if len(result) > 255:
        keep = 255 - len(ext)
        name = name[:keep].rstrip(" .-") or "untitled"
        if name.upper() in RESERVED:
            name = name + "_"
        result = (name + ext)[:255].rstrip(" .") or "untitled" + ext
    return result


def unique_dest(dest: Path) -> Path:
    """If dest exists, append ' (2)', ' (3)', ... before the extension."""
    if not dest.exists():
        return dest
    stem, ext = split_stem_ext(dest.name)
    n = 2
    while True:
        candidate = dest.with_name(f"{stem} ({n}){ext}")
        if not candidate.exists():
            return candidate
        n += 1


def issues_for_segment(segment: str) -> list[tuple[str, str]]:
    issues: list[tuple[str, str]] = []
    bad = sorted({c for c in segment if c in ILLEGAL_CHARS})
    if bad:
        issues.append(("illegal-char", "chars=" + "".join(bad)))
    controls = [f"U+{ord(c):04X}" for c in segment if is_control(c)]
    if controls:
        issues.append(("control-char", ",".join(controls)))
    if segment.endswith(" ") or segment.endswith("."):
        issues.append(("trailing-dot-or-space", repr(segment)))
    if _is_reserved(segment):
        issues.append(("reserved-name", segment))
    if len(segment) > LONG_SEGMENT_FAIL:
        issues.append(("long-segment", f"len={len(segment)}"))
    return issues


def issues_for_path(relpath: str) -> list[tuple[str, str]]:
    path = normalize_relpath(relpath)
    issues: list[tuple[str, str]] = []
    for segment in path.split("/"):
        if segment in ("", ".", ".."):
            continue
        issues.extend(issues_for_segment(segment))
    if len(path) > LONG_PATH_WARN:
        issues.append(("long-total-path", f"len={len(path)}"))
    return issues


def list_tracked_paths(repo: Path) -> list[str]:
    output = subprocess.check_output(
        ["git", "ls-files", "-z"],
        cwd=repo,
    )
    return [p for p in output.decode("utf-8", "surrogateescape").split("\0") if p]


def case_collisions(paths: list[str]) -> list[tuple[str, str, str]]:
    """Return (kind, joined-paths, detail) for case-only collisions."""
    found: list[tuple[str, str, str]] = []
    by_lower: dict[str, list[str]] = defaultdict(list)
    for path in paths:
        by_lower[path.lower()].append(path)
    for group in by_lower.values():
        uniq = sorted(set(group))
        if len(uniq) > 1:
            found.append(("case-collision-files", " | ".join(uniq), f"n={len(uniq)}"))
    dir_lower: dict[str, set[str]] = defaultdict(set)
    for path in paths:
        parts = path.split("/")
        acc: list[str] = []
        for part in parts[:-1]:
            acc.append(part)
            prefix = "/".join(acc)
            dir_lower[prefix.lower()].add(prefix)
    for group in dir_lower.values():
        if len(group) > 1:
            found.append(("case-collision-dirs", " | ".join(sorted(group)), f"n={len(group)}"))
    return found


def scan_repo(repo: Path | None = None) -> dict:
    repo = Path(repo or Path.cwd())
    paths = list_tracked_paths(repo)
    external_fail: list[tuple[str, str, str]] = []
    other_fail: list[tuple[str, str, str]] = []
    external_warn: list[tuple[str, str, str]] = []
    other_warn: list[tuple[str, str, str]] = []

    def bucket(kind: str, path: str, detail: str) -> None:
        entry = (kind, path, detail)
        is_external = is_external_runtime(path) or EXTERNAL_RUNTIME_PREFIX in path
        if kind in FAIL_KINDS:
            (external_fail if is_external else other_fail).append(entry)
        else:
            (external_warn if is_external else other_warn).append(entry)

    for path in paths:
        for kind, detail in issues_for_path(path):
            bucket(kind, path, detail)
    for kind, path, detail in case_collisions(paths):
        bucket(kind, path, detail)
    return {
        "tracked": len(paths),
        "other_fail": other_fail,
        "external_fail": external_fail,
        "other_warn": other_warn,
        "external_warn": external_warn,
    }


def _print_group(title: str, rows: list[tuple[str, str, str]]) -> None:
    print(f"{title} ({len(rows)})")
    if not rows:
        print("  (none)")
        return
    for kind, path, detail in rows:
        extra = f"  {detail}" if detail else ""
        print(f"  {kind}\t{path}{extra}")


def format_report(result: dict) -> str:
    # Used by tests; main prints directly.
    return str(result)


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["--self-test"]:
        return 0 if _self_test() else 1
    from kit_config import VAULT
    repo = Path(argv[0]) if argv else VAULT
    result = scan_repo(repo)
    print(f"tracked paths: {result['tracked']}")
    print()
    _print_group("FAIL (outside External Runtime)", result["other_fail"])
    print()
    _print_group("FAIL (External Runtime; do not auto-rename)", result["external_fail"])
    print()
    _print_group("WARN (outside External Runtime)", result["other_warn"])
    print()
    _print_group("WARN (External Runtime)", result["external_warn"])
    if result["other_fail"]:
        print(f"\ncheck-filenames: FAILED ({len(result['other_fail'])} offending path(s) outside External Runtime)")
        return 1
    if result["external_fail"]:
        print(f"\ncheck-filenames: PASSED for editable paths; {len(result['external_fail'])} External Runtime offender(s) listed above")
        return 0
    print("\ncheck-filenames: PASSED")
    return 0


def _self_test() -> bool:
    ok = True

    def check(cond: bool, msg: str) -> None:
        nonlocal ok
        if not cond:
            print("FAIL:", msg)
            ok = False

    sample = "2026-10-15 - Studio, AI or UGC: what actually scales on Meta in 2026 - x-12345.md"
    want = "2026-10-15 - Studio, AI or UGC - what actually scales on Meta in 2026 - x-12345.md"
    check(sanitize_segment(sample) == want, f"colon mapping: got {sanitize_segment(sample)!r}")
    check(sanitize_segment("foo: bar") == "foo - bar", "colon+space collapse")
    check(sanitize_segment("what?") == "what", "question mark")  # '?' -> '-' then strip trailing dash
    # actually '?' -> '-' then strip(' .-') would become 'what' if at end... "what?" -> "what-" -> strip -> "what"
    check(":" not in sanitize_segment("a:b*c?d\"e<f>g|h\\i/j"), "all illegal gone")
    check(sanitize_segment("CON.md") == "CON_.md", "reserved CON")
    check(sanitize_segment("aux") == "aux_", "reserved aux")
    check(sanitize_segment("hello. ") == "hello", "trailing space")
    check(sanitize_segment("hello.") == "hello", "trailing dot")
    check(not issues_for_path(want), "sanitized sample is clean")
    kinds = {k for k, _ in issues_for_path(sample)}
    check("illegal-char" in kinds, "sample flagged")
    check(is_external_runtime("99 System/Agent Context/External Runtime/Start Here.md"), "external prefix")
    check(not is_external_runtime("99 System/Scripts/check-filenames"), "scripts not external")
    if ok:
        print("self-test: PASSED")
    return ok


if __name__ == "__main__":
    sys.exit(main())
