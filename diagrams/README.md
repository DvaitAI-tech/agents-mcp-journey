# Diagrams

Mermaid diagrams for the learning hub. Source = `.mmd`, rendered = `.svg`.

## Render a diagram

```bash
mmdc -i curriculum-map.mmd -o curriculum-map.svg -b transparent -p puppeteer-config.json
```

`-p puppeteer-config.json` points mermaid-cli at the installed `chrome-headless-shell`
(mermaid needs a headless browser to render). If the Chrome path/version changes,
update `puppeteer-config.json`, or reinstall with:

```bash
npx -y puppeteer browsers install chrome-headless-shell
```

## Tip: no render needed for reading

Inline ```` ```mermaid ```` code blocks inside the markdown docs render directly in
VSCode's Markdown preview (install "Markdown Preview Mermaid Support") and on GitHub.
The `.svg` files are only for embedding/exporting standalone images.

## Diagrams

| File | Shows |
|---|---|
| `curriculum-map` | The whole 6-month curriculum at a glance |
| `agent-architecture` | M1 · the 4 parts of any agent + the loop (with MCP teaser) |

_(more added per module: mcp-architecture, multi-agent-orchestration, a2a-flow)_
