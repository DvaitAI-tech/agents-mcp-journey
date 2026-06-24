#!/usr/bin/env python3
"""
learning/serve.py — a tiny, zero-dependency markdown reader for the curriculum.

Run it, open the browser, read the whole `learning/` hub as a clean site:
    python serve.py            # → http://localhost:8800 (auto-opens)
    python serve.py 9000       # → custom port

What it does
  - Auto-discovers every .md file under this folder and builds a sidebar.
  - Renders markdown in the browser (marked.js), with:
      * Mermaid diagrams  (```mermaid code fences → live diagrams)
      * syntax-highlighted code (highlight.js)
      * working relative image/SVG links (e.g. diagrams/curriculum-map.svg)
      * .md links that navigate inside the reader (no page reload)
  - Re-reads files on every request, so editing a .md + refreshing shows it.

No pip installs, no build step. Only Python's standard library is used; the
markdown/diagram rendering happens client-side via CDN scripts (needs internet
the first time to fetch them, then the browser caches them).
"""

from __future__ import annotations

import json
import mimetypes
import os
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

BASE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DOC = "README.md"


def _safe_path(rel: str) -> str | None:
    """Resolve `rel` under BASE; return absolute path or None if it escapes."""
    rel = (rel or "").lstrip("/").replace("\\", "/")
    full = os.path.abspath(os.path.join(BASE, rel))
    if full == BASE or full.startswith(BASE + os.sep):
        return full
    return None


def discover_markdown() -> list[str]:
    """All .md files under BASE, as POSIX-style relative paths, sorted."""
    found: list[str] = []
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "__pycache__"}]
        for name in files:
            if name.lower().endswith(".md"):
                rel = os.path.relpath(os.path.join(root, name), BASE)
                found.append(rel.replace(os.sep, "/"))
    # Top-level docs first (README, ROADMAP, RESOURCES, TRACKER), then the rest.
    top_order = {"README.md": 0, "ROADMAP.md": 1, "RESOURCES.md": 2, "TRACKER.md": 3}
    found.sort(key=lambda p: (0 if "/" not in p else 1,
                              top_order.get(p, 99), p.lower()))
    return found


def build_tree(paths: list[str]) -> dict:
    """Nest the flat path list into a folder tree for the sidebar."""
    tree: dict = {"dirs": {}, "files": []}
    for p in paths:
        parts = p.split("/")
        node = tree
        for part in parts[:-1]:
            node = node["dirs"].setdefault(part, {"dirs": {}, "files": []})
        node["files"].append((parts[-1], p))
    return tree


def render_sidebar(node: dict, depth: int = 0) -> str:
    html = ""
    for fname, path in node["files"]:
        label = fname[:-3] if fname.lower().endswith(".md") else fname
        html += (
            f'<a class="doc" data-path="{path}" href="#{path}" '
            f'style="padding-left:{12 + depth * 14}px">{label}</a>'
        )
    for dname, child in sorted(node["dirs"].items()):
        html += (
            f'<div class="folder" style="padding-left:{12 + depth * 14}px">'
            f'{dname}/</div>'
        )
        html += render_sidebar(child, depth + 1)
    return html


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Learning Hub — NK</title>
<link rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/highlight.js@11/styles/github-dark.min.css">
<style>
  :root {{
    --bg:#0d1117; --panel:#11161d; --border:#222b36; --text:#c9d1d9;
    --muted:#8b949e; --accent:#a78bfa; --link:#7aa2f7;
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font:15px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;
    background:var(--bg); color:var(--text); }}
  #shell {{ display:flex; min-height:100vh; }}
  #side {{ width:280px; flex:0 0 280px; background:var(--panel);
    border-right:1px solid var(--border); padding:18px 0; position:sticky;
    top:0; height:100vh; overflow-y:auto; }}
  #side h1 {{ font-size:15px; margin:0 0 4px; padding:0 16px; color:var(--accent);
    letter-spacing:.3px; }}
  #side .sub {{ font-size:11px; color:var(--muted); padding:0 16px 14px;
    border-bottom:1px solid var(--border); margin-bottom:10px; }}
  a.doc {{ display:block; color:var(--text); text-decoration:none; padding:5px 16px;
    font-size:13.5px; border-left:2px solid transparent; }}
  a.doc:hover {{ background:#161c24; color:#fff; }}
  a.doc.active {{ border-left-color:var(--accent); background:#161c24;
    color:#fff; font-weight:600; }}
  .folder {{ color:var(--muted); font-size:11px; text-transform:uppercase;
    letter-spacing:.5px; margin:12px 0 2px; }}
  #main {{ flex:1; min-width:0; display:flex; justify-content:center; }}
  #doc {{ max-width:820px; width:100%; padding:42px 48px 120px; }}
  #doc h1,#doc h2,#doc h3 {{ line-height:1.3; }}
  #doc h1 {{ border-bottom:1px solid var(--border); padding-bottom:.3em; }}
  #doc h2 {{ border-bottom:1px solid var(--border); padding-bottom:.25em;
    margin-top:1.8em; }}
  #doc a {{ color:var(--link); }}
  #doc code {{ background:#161c24; padding:.15em .4em; border-radius:5px;
    font-size:.88em; }}
  #doc pre {{ background:#161c24; padding:14px 16px; border-radius:8px;
    overflow:auto; border:1px solid var(--border); }}
  #doc pre code {{ background:none; padding:0; }}
  #doc table {{ border-collapse:collapse; width:100%; margin:1em 0; display:block;
    overflow-x:auto; }}
  #doc th,#doc td {{ border:1px solid var(--border); padding:7px 12px;
    text-align:left; }}
  #doc th {{ background:#161c24; }}
  #doc tr:nth-child(even) {{ background:#0f141b; }}
  #doc blockquote {{ border-left:3px solid var(--accent); margin:1em 0;
    padding:.2em 1em; color:var(--muted); background:#11161d; }}
  #doc img,#doc svg {{ max-width:100%; }}
  #doc .mermaid {{ background:#fff; border-radius:8px; padding:14px; margin:1em 0;
    text-align:center; }}
  #doc hr {{ border:none; border-top:1px solid var(--border); margin:2em 0; }}
  .crumb {{ color:var(--muted); font-size:12px; margin-bottom:18px; }}
</style>
</head>
<body>
<div id="shell">
  <nav id="side">
    <h1>📚 Learning Hub</h1>
    <div class="sub">6-month Agents &amp; MCP curriculum</div>
    {sidebar}
  </nav>
  <div id="main"><article id="doc">Loading…</article></div>
</div>

<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/highlight.js@11/lib/highlight.min.js"></script>
<script type="module">
  import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
  mermaid.initialize({{ startOnLoad:false, theme:"default" }});

  const docEl = document.getElementById("doc");
  const dirOf = p => p.includes("/") ? p.slice(0, p.lastIndexOf("/")) : "";
  const join = (dir, rel) => {{
    if (/^([a-z]+:)?\\/\\//i.test(rel) || rel.startsWith("/")) return rel;
    const parts = (dir ? dir.split("/") : []).concat(rel.split("/"));
    const out = [];
    for (const part of parts) {{
      if (part === "." || part === "") continue;
      if (part === "..") out.pop(); else out.push(part);
    }}
    return out.join("/");
  }};

  function setActive(path) {{
    document.querySelectorAll("a.doc").forEach(a =>
      a.classList.toggle("active", a.dataset.path === path));
  }}

  async function load(path) {{
    path = path || "{default_doc}";
    setActive(path);
    let md;
    try {{
      const r = await fetch("/api/doc?path=" + encodeURIComponent(path));
      if (!r.ok) throw new Error(await r.text());
      md = await r.text();
    }} catch (e) {{
      docEl.innerHTML = "<p style='color:#f85149'>Could not load <code>" +
        path + "</code>: " + e.message + "</p>";
      return;
    }}
    const dir = dirOf(path);
    docEl.innerHTML =
      '<div class="crumb">' + path + '</div>' + marked.parse(md);

    // Fix relative <img>/<a> so images load and .md links navigate in-app.
    docEl.querySelectorAll("img[src]").forEach(img => {{
      const src = img.getAttribute("src");
      if (!/^([a-z]+:)?\\/\\//i.test(src) && !src.startsWith("/"))
        img.src = "/file?path=" + encodeURIComponent(join(dir, src));
    }});
    docEl.querySelectorAll("a[href]").forEach(a => {{
      const href = a.getAttribute("href");
      if (href.startsWith("#")) return;
      if (/\\.md($|[#?])/i.test(href) && !/^[a-z]+:\\/\\//i.test(href)) {{
        const target = join(dir, href.split("#")[0]);
        a.href = "#" + target;
        a.addEventListener("click", ev => {{ ev.preventDefault();
          location.hash = target; }});
      }} else if (!/^([a-z]+:)?\\/\\//i.test(href) && !href.startsWith("/")) {{
        a.href = "/file?path=" + encodeURIComponent(join(dir, href));
        a.target = "_blank";
      }} else {{ a.target = "_blank"; }}
    }});

    // Mermaid: turn ```mermaid fences into live diagrams.
    const blocks = docEl.querySelectorAll("pre code.language-mermaid");
    let i = 0;
    for (const code of blocks) {{
      const div = document.createElement("div");
      div.className = "mermaid";
      div.textContent = code.textContent;
      code.closest("pre").replaceWith(div);
    }}
    if (docEl.querySelector(".mermaid")) {{
      try {{ await mermaid.run({{ nodes: docEl.querySelectorAll(".mermaid") }}); }}
      catch (e) {{ console.warn("mermaid:", e); }}
    }}
    // Highlight remaining code blocks.
    docEl.querySelectorAll("pre code:not(.language-mermaid)").forEach(b => {{
      try {{ hljs.highlightElement(b); }} catch (e) {{}}
    }});
    window.scrollTo(0, 0);
  }}

  window.addEventListener("hashchange", () => load(decodeURIComponent(location.hash.slice(1))));
  load(decodeURIComponent(location.hash.slice(1)));
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # quieter console
        pass

    def _send(self, code: int, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        route = parsed.path
        qs = parse_qs(parsed.query)

        if route == "/":
            tree = build_tree(discover_markdown())
            page = PAGE.format(
                sidebar=render_sidebar(tree),
                default_doc=DEFAULT_DOC,
            )
            return self._send(200, page.encode("utf-8"), "text/html; charset=utf-8")

        if route == "/api/doc":
            full = _safe_path(qs.get("path", [""])[0])
            if not full or not os.path.isfile(full):
                return self._send(404, b"Not found", "text/plain")
            with open(full, "r", encoding="utf-8") as f:
                return self._send(200, f.read().encode("utf-8"),
                                  "text/plain; charset=utf-8")

        if route == "/file":
            full = _safe_path(qs.get("path", [""])[0])
            if not full or not os.path.isfile(full):
                return self._send(404, b"Not found", "text/plain")
            ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
            with open(full, "rb") as f:
                return self._send(200, f.read(), ctype)

        self._send(404, b"Not found", "text/plain")

    do_HEAD = do_GET


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8800
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = f"http://localhost:{port}"
    n = len(discover_markdown())
    print(f"Learning Hub reader - serving {n} markdown files from:\n   {BASE}")
    print(f"\n   Open {url}  (Ctrl+C to stop)\n")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.shutdown()


if __name__ == "__main__":
    main()
