"""Shared Stage 1 link and media handling."""
from copy import deepcopy
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


from kit_config import OPERATOR, REVIEWER
QUESTIONS = "Questions for " + REVIEWER
ASK = "ask_" + REVIEWER.lower()
YT_RX = re.compile(r"(?:https?://)?(?:www\.|m\.|music\.)?(?:youtube\.com/(?:watch\?(?:[^\s#:]*?&)?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})", re.I)
X_RX = re.compile(r"https?://(?:(?:www|mobile)\.)?(?:x|twitter)\.com/(?:i/web|[\w]+)/status(?:es)?/(\d+)", re.I)


def save(path, obj):
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")
    tmp.replace(path)


def now():
    return datetime.now(timezone.utc).isoformat()


def outside(url):
    host = urlsplit(url).hostname or ""
    return url.startswith(("https://", "http://")) and not YT_RX.search(url) and not any(
        host == h or host.endswith("." + h) for h in ("x.com", "twitter.com", "t.co", "youtube.com", "youtu.be"))


def media_keys(post):
    keys = list((post.get("attachments") or {}).get("media_keys") or [])
    article = post.get("article") or {}
    for m in (article.get("media_entities") or []) + [article.get("cover_media")]:
        if isinstance(m, dict) and m.get("media_key"):
            keys.append(m["media_key"])
    return list(dict.fromkeys(keys))


def linked_sources(rows, media, users=None):
    posts = []
    for row in rows:
        post = row.get("x_post") or row.get("post")
        if not isinstance(post, dict) or not post.get("id"):
            continue
        posts.append(post)
        inc = row.get("includes") or {}
        for m in inc.get("media") or row.get("media") or []:
            media[m["media_key"]] = m
        if users is not None:
            users.update({u["id"]: u for u in inc.get("users") or []})
    return posts


def merge_copy(old, new, path, conflicts):
    if old is None:
        return deepcopy(new)
    if new is None or old == new:
        return old
    if isinstance(old, dict) and isinstance(new, dict):
        merged = old.copy()
        for key, value in new.items():
            merged[key] = merge_copy(old.get(key), value, f"{path}.{key}", conflicts)
        return merged
    conflicts.add(path)
    if path.endswith(".urls") and isinstance(old, list) and isinstance(new, list):
        rows = {}
        for row in old + new:
            key = row.get("url") or row.get("expanded_url") or json.dumps(row, sort_keys=True)
            rows[key] = merge_copy(rows.get(key), row, path + "[]", conflicts)
        return list(rows.values())
    if path.endswith(".media_keys") and isinstance(old, list) and isinstance(new, list):
        return list(dict.fromkeys(old + new))
    if isinstance(old, (list, str)) and isinstance(new, type(old)) and len(new) > len(old):
        return deepcopy(new)
    return old


def lookup_index(data, conflicts=None):
    """Build a detached view. Keep raw copies as evidence for each conflict."""
    conflicts = set() if conflicts is None else conflicts
    posts, users, media = {}, {}, {}

    def visit(item):
        if isinstance(item, list):
            for part in item:
                visit(part)
        elif isinstance(item, dict):
            if "data" in item or "includes" in item or "id" in item and "text" in item:
                inc = item.get("includes") or {}
                direct = item.get("data", item if "id" in item else []) or []
                rows = direct if isinstance(direct, list) else [direct]
                for post in rows + (inc.get("posts") or []) + (inc.get("tweets") or []):
                    key = str(post["id"])
                    old = posts.get(key)
                    if old and old.get("edit_history_tweet_ids") != post.get("edit_history_tweet_ids"):
                        conflicts.add(key + ".edit_history_tweet_ids")
                        if not (old.get("note_tweet") or old.get("note_post")) and (post.get("note_tweet") or post.get("note_post")):
                            posts[key] = deepcopy(post)
                        continue
                    posts[key] = merge_copy(old, post, key, conflicts)
                for kind, table, field in (("users", users, "id"), ("media", media, "media_key")):
                    for row in inc.get(kind) or []:
                        key = row[field]
                        table[key] = merge_copy(table.get(key), row, f"{kind}.{key}", conflicts)
            else:
                for value in item.values():
                    visit(value)
    visit(data)
    index = {}
    for key, post in posts.items():
        refs = (post.get("referenced_posts") or []) + (post.get("referenced_tweets") or [])
        related = [posts[r["id"]] for r in refs if r.get("id") in posts]
        owners = [post] + related
        authors = dict.fromkeys(p.get("author_id") for p in owners)
        keys = dict.fromkeys(k for p in owners for k in media_keys(p))
        index[key] = post, dict(posts=related, users=[users[i] for i in authors if i in users],
                                media=[media[k] for k in keys if k in media])
    return index


def capture_view(raw, rid, load, supplement=None):
    """Normalize copies in memory. Keep page membership and stream metadata."""
    paths = [raw / f"{rid}.{kind}.json" for kind in ("root", "refs", "thread", "refthread", "replies")]
    files = {p: deepcopy(load(p)) for p in paths if p.exists()}
    conflicts = set()
    pages = [page for v in files.values() for page in (v if isinstance(v, list) else [v]) if page]
    index = lookup_index([pages, supplement], conflicts)
    additions = lookup_index(supplement) if supplement else {}
    for page in pages:
        inc = page.get("includes") or {}
        page["includes"] = inc
        users, media = {}, {}
        # A lookup can supply the parent itself as well as its author or media.
        if additions:
            present = {p["id"] for kind in ("posts", "tweets") for p in inc.get(kind) or []}
            for post in page.get("data") or []:
                for parent in index[str(post["id"])][1]["posts"]:
                    if parent["id"] not in additions:
                        continue
                    if parent["id"] not in present:
                        inc.setdefault("posts", []).append(parent)
                        present.add(parent["id"])
        for obj, field in ((page, "data"), (inc, "posts"), (inc, "tweets")):
            if not obj.get(field):
                continue
            obj[field] = [index[str(p["id"])][0] for p in obj[field]]
            for post in obj[field]:
                info = index[str(post["id"])][1]
                users.update({u["id"]: u for u in info["users"]})
                media.update({m["media_key"]: m for m in info["media"]})
        inc.update(users=list(users.values()), media=list(media.values()))

    def get(path, default=None):
        if path in files:
            return files[path]
        return load(path, default)
    return get, sorted(conflicts)


def checked_refs(pages, refs):
    # A legacy page without an anchor can only prove a single target.
    targets = {i for _, i, post in refs if post}
    checked = set()
    for page in pages:
        target = page.get("target") or page.get("broad_fallback")
        if not target and len(targets) == 1:
            target = next(iter(targets))
        if target and not page.get("errors") and not page.get("timeline_checked"):
            checked.add(target)
    return checked


def unfinished(rid, thread, ref_pages, refs):
    streams = {}
    for role, pages in (("thread", thread), ("refthread", ref_pages)):
        for page in pages:
            meta = page.get("meta") or {}
            target = page.get("target") or page.get("broad_fallback") or (
                rid if role == "thread" else refs[0][1] if len(refs) == 1 else None)
            timeline = bool(page.get("timeline_checked") or "previous_token" in meta and "request_cursor" not in page)
            key = (role, target, timeline, bool(page.get("broad_fallback")))
            pending = streams.setdefault(key, [])
            if "request_cursor" in page:
                cursor = page["request_cursor"]
                if cursor in pending:
                    pending.remove(cursor)
            elif pending and target:
                pending.pop()
            if meta.get("next_token"):
                pending.append(meta["next_token"])
    for (role, target, timeline, broad), cursors in streams.items():
        for cursor in cursors:
            yield dict(id=rid, role=role, target=target, timeline_checked=timeline,
                       broad_fallback=broad, next_token=cursor)


def unresolved_links(sources, linked, known_ids):
    good = [row for row in linked if (row.get("text") or "").strip() and not row.get("error")
            and not row.get("link_fetch_hold") and 200 <= (row.get("status") or 0) < 400]
    known_ids = known_ids | {(row.get("x_post") or row.get("post") or {}).get("id") for row in good}
    resolved = {url for row in good
                for url in (row.get("url"), row.get("final_url")) if url}
    missing = set()
    for post in sources:
        note = post.get("note_tweet") or post.get("note_post") or {}
        entities = [(u.get("url"), u.get("unwound_url") or u.get("expanded_url"))
                    for body in (post, note) for u in (body.get("entities") or {}).get("urls") or []]
        expanded = {short for short, url in entities if url and short != url}
        urls = [url or short for short, url in entities]
        urls += [m.rstrip(".,;!") for m in re.findall(r"""https?://[^\s<>"')\]]+""", note.get("text") or post.get("text") or "")]
        for url in urls:
            if not url or url in expanded or url in resolved or YT_RX.search(url):
                continue
            target = X_RX.match(url)
            if target:
                if target[1] not in known_ids:
                    missing.add(url)
            elif outside(url) or urlsplit(url).hostname == "t.co":
                missing.add(url)
    return sorted(missing)


def linked_row(url, post, inc):
    users = [u for u in inc.get("users", []) if u["id"] == post.get("author_id")]
    media = [m for m in inc.get("media", []) if m["media_key"] in media_keys(post)]
    text = (post.get("note_tweet") or post.get("note_post") or {}).get("text") or post.get("text", "")
    art = post.get("article") or {}
    if art:
        text += "\n\n" + (art.get("plain_text") or art.get("text") or "")
        for code in (art.get("entities") or {}).get("code", []):
            text += "\n\n" + ((code.get("code") if isinstance(code, dict) else code) or "")
    return dict(url=url, final_url=url, status=200, route="linked-x", fetched_at=now(),
                text=text, x_post=post, includes=dict(users=users, media=media, posts=inc.get("posts", [])))


def safe_key(key):
    if not re.fullmatch(r"[\w-]+", key):
        raise ValueError("Invalid media key")
    return key
