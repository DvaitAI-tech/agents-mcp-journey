"""
sync_curriculum.py — push the MARKDOWN curriculum → Supabase.

MARKDOWN IS THE SINGLE SOURCE OF TRUTH. You maintain everything in one place:

  • Per-module checklist + your ticks  →  modules/<slug>-*/CHECKLIST.md   (edit these weekly)
  • Module metadata (title/track/lab)  →  curriculum.json                  (edit rarely)

Then run:

    python sync_curriculum.py

It parses each module's CHECKLIST.md, derives the items + which are ticked +
status/progress, and pushes:
  • definition (items)         → learning_curriculum   (on_conflict=slug)
  • progress (status/%/ticks)  → learning_modules       (on_conflict=slug)

The NK//OS website is now a READ-ONLY mirror — it shows what the markdown says.
No more ticking in two places. Edit markdown, run sync, refresh the dashboard.

Modules with no CHECKLIST.md yet (m2–m6) sync their metadata only; their
progress row is left untouched so you can still set it manually on the web
until you author their checklist.

Zero dependencies (stdlib only). Supabase creds are read (never hardcoded), in order:
  1. env vars SUPABASE_URL / SUPABASE_ANON_KEY (or NEXT_PUBLIC_* equivalents)
  2. a dotenv file pointed to by env var SUPABASE_ENV_FILE
  3. a local ./.env or ./.env.local in this folder (git-ignored)
See .env.example. Run the learning_curriculum.sql + learning_modules.sql once first.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CURRICULUM = HERE / "curriculum.json"
MODULES_DIR = HERE / "modules"


def env_candidates() -> list[Path]:
    """Dotenv files to try for Supabase creds — no project paths hardcoded.
    Set SUPABASE_ENV_FILE to reuse creds from another project's .env.local."""
    paths: list[Path] = []
    custom = os.getenv("SUPABASE_ENV_FILE")
    if custom:
        paths.append(Path(custom).expanduser())
    paths.append(HERE / ".env")
    paths.append(HERE / ".env.local")
    return paths

# ── Markdown parsing ─────────────────────────────────────────────────────────

ITEM_RE = re.compile(r"^\s*[-*]\s*\[(?P<mark>[ xX*])\]\s+(?P<label>.+?)\s*$")
HEADING_RE = re.compile(r"^\s*(#{1,6})\s+(?P<text>.+?)\s*$")
# trailing italic note like  *(done together 06-16)*
TRAILING_NOTE_RE = re.compile(r"\s*\*\([^)]*\)\*\s*$")


def _clean_label(text: str) -> str:
    """Strip markdown emphasis / backticks / trailing notes → plain readable label."""
    text = TRAILING_NOTE_RE.sub("", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<!\*)\*(?!\*)", "", text)  # stray single * emphasis
    return re.sub(r"\s+", " ", text).strip()


def _slugify(label: str, used: set[str]) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")[:48] or "item"
    slug = base
    n = 2
    while slug in used:
        slug = f"{base}-{n}"
        n += 1
    used.add(slug)
    return slug


def parse_checklist(path: Path) -> list[dict]:
    """Return ordered [{id, label, group, done}] from a CHECKLIST.md."""
    items: list[dict] = []
    used_ids: set[str] = set()
    group = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        h = HEADING_RE.match(raw)
        if h:
            group = _clean_label(h.group("text"))
            continue
        m = ITEM_RE.match(raw)
        if not m:
            continue
        label = _clean_label(m.group("label"))
        if not label:
            continue
        items.append({
            "id": _slugify(label, used_ids),
            "label": label,
            "group": group,
            "done": m.group("mark") in ("x", "X", "*"),
        })
    return items


def find_checklist(slug: str) -> Path | None:
    """modules/<slug>-*/CHECKLIST.md  (e.g. m1 → m1-what-is-an-agent)."""
    if not MODULES_DIR.exists():
        return None
    for d in sorted(MODULES_DIR.iterdir()):
        if d.is_dir() and (d.name == slug or d.name.startswith(f"{slug}-")):
            cl = d / "CHECKLIST.md"
            if cl.exists():
                return cl
    return None


# ── Build rows ───────────────────────────────────────────────────────────────

def build() -> tuple[list[dict], list[dict]]:
    """Returns (curriculum_rows, progress_rows). progress_rows only for modules
    that actually have a CHECKLIST.md."""
    data = json.loads(CURRICULUM.read_text(encoding="utf-8"))
    curriculum_rows: list[dict] = []
    progress_rows: list[dict] = []
    first_unfinished_marked = False

    for m in data["modules"]:
        slug = m["slug"]
        cl = find_checklist(slug)
        parsed = parse_checklist(cl) if cl else []
        items = [{"id": i["id"], "label": i["label"], "group": i["group"]} for i in parsed]

        curriculum_rows.append({
            "slug": slug,
            "seq": m.get("seq", 0),
            "num": m.get("num", ""),
            "month": m.get("month", 0),
            "track": m.get("track", ""),
            "title": m.get("title", ""),
            "summary": m.get("summary", ""),
            "lab": m.get("lab", ""),
            "items": items,
        })

        if not parsed:
            continue  # no markdown checklist → don't touch its progress row

        total = len(parsed)
        checked = sum(1 for i in parsed if i["done"])
        progress = round(checked / total * 100)
        if checked == total:
            status = "done"
        elif checked > 0:
            status = "active"
        elif not first_unfinished_marked:
            status = "active"   # the next module up = active even with 0 ticks
        else:
            status = "locked"
        if status != "done":
            first_unfinished_marked = True

        progress_rows.append({
            "slug": slug,
            "status": status,
            "progress": progress,
            "checklist": {i["id"]: i["done"] for i in parsed},
        })
        print(f"  {slug}: {checked}/{total} ticked -> {status} ({progress}%)")

    return curriculum_rows, progress_rows


# ── Supabase ─────────────────────────────────────────────────────────────────

def _parse_env_file(path: Path) -> dict:
    out: dict[str, str] = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        out[key.strip()] = val.strip().strip('"').strip("'")
    return out


def find_creds() -> tuple[str, str]:
    url = os.getenv("SUPABASE_URL") or os.getenv("NEXT_PUBLIC_SUPABASE_URL")
    key = os.getenv("SUPABASE_ANON_KEY") or os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
    if url and key:
        return url.rstrip("/"), key
    for path in env_candidates():
        env = _parse_env_file(path)
        url = env.get("SUPABASE_URL") or env.get("NEXT_PUBLIC_SUPABASE_URL")
        key = env.get("SUPABASE_ANON_KEY") or env.get("NEXT_PUBLIC_SUPABASE_ANON_KEY")
        if url and key:
            print(f"  (creds from {path})")
            return url.rstrip("/"), key
    raise SystemExit(
        "Could not find SUPABASE_URL / SUPABASE_ANON_KEY.\n"
        "Set them as env vars, or set SUPABASE_ENV_FILE to a .env file, or create a\n"
        "local .env here (see .env.example). Creds are never committed."
    )


def upsert(url: str, key: str, table: str, rows: list[dict]) -> None:
    if not rows:
        return
    endpoint = f"{url}/rest/v1/{table}?on_conflict=slug"
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(rows).encode("utf-8"),
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Prefer": "resolution=merge-duplicates,return=minimal",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            if resp.status not in (200, 201, 204):
                raise SystemExit(f"Unexpected {resp.status} on {table}: {resp.read().decode()[:300]}")
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:400]
        raise SystemExit(
            f"HTTP {e.code} from Supabase on '{table}': {body}\n"
            "Did you run learning_curriculum.sql + learning_modules.sql first?"
        )
    except urllib.error.URLError as e:
        host = urllib.parse.urlsplit(url).hostname
        raise SystemExit(
            f"Could not reach Supabase host '{host}' ({e.reason}).\n"
            f"That project URL may be wrong or the project may not exist.\n"
            f"Open https://{host} in a browser — if it doesn't load, fix SUPABASE_URL\n"
            f"(in your .env / SUPABASE_ENV_FILE) to a real, existing Supabase project."
        )


def main() -> None:
    print(f"Parsing markdown curriculum under {MODULES_DIR.name}/ ...")
    curriculum_rows, progress_rows = build()
    url, key = find_creds()
    print(f"  target host: {urllib.parse.urlsplit(url).hostname}")
    print(f"Upserting {len(curriculum_rows)} modules -> learning_curriculum ...")
    upsert(url, key, "learning_curriculum", curriculum_rows)
    print(f"Upserting {len(progress_rows)} progress rows -> learning_modules ...")
    upsert(url, key, "learning_modules", progress_rows)
    print(f"OK - Synced. Modules: {', '.join(r['slug'] for r in curriculum_rows)}")


if __name__ == "__main__":
    main()
