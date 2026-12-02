# Client examples

Start with the trial file for your client (no key, no header). Catalog and workflow tools are free, and document and calculator tools include 3 free trial calls a day per network (documents are marked PREVIEW). Switch to the `-with-key` file after you buy a credit pack.

| File | Client | Paste into |
|---|---|---|
| `cursor-mcp.json` | Cursor, trial | `~/.cursor/mcp.json` or `.cursor/mcp.json` |
| `cursor-mcp-with-key.json` | Cursor, with key | same (or use `"Bearer ${env:ALLAI_API_KEY}"`) |
| `copilot-mcp.json` | VS Code / GitHub Copilot, portable `mcpServers` format, trial | workspace `.mcp.json` or `~/.copilot/mcp-config.json` |
| `vscode-mcp.json` | VS Code legacy `servers` format, trial | `.vscode/mcp.json` |
| `vscode-mcp-with-key.json` | VS Code legacy format, with key (VS Code prompts for it) | `.vscode/mcp.json` |
| `claude-desktop-config.json` | Claude Desktop via `mcp-remote`, trial | `claude_desktop_config.json` |
| `claude-desktop-config-with-key.json` | Claude Desktop via `mcp-remote`, with key in `env.AUTH_HEADER` | `claude_desktop_config.json` |
| `claude-code.mcp.json` | Claude Code, trial | project `.mcp.json` |
| `claude-code-with-key.mcp.json` | Claude Code, with key from `$ALLAI_API_KEY` | project `.mcp.json` |

Claude Code commands:

- Trial: `claude mcp add --transport http allai-api https://allai-api.allaihq.workers.dev/mcp`
- With key: `claude mcp add --transport http allai-api https://allai-api.allaihq.workers.dev/mcp --header "Authorization: Bearer ak_live_YOUR_KEY"`

Notes:

- Replace `ak_live_YOUR_KEY` with your real key. A placeholder or malformed key is ignored: the call runs as the free trial and the response includes a billing warning.
- Claude Desktop with a key: keep `Authorization:${AUTH_HEADER}` with no space after the colon, and put `Bearer ak_live_...` in `env.AUTH_HEADER`. This avoids the Windows/npx argument-splitting problem with spaces in `args`.
- Claude.ai / Claude Desktop "Add custom connector" with the URL works for the free trial only; use the mcp-remote config or Claude Code for a key.
- VS Code: the `.vscode/mcp.json` `servers` format is documented by Microsoft as deprecated (removal planned February 2027). New Copilot setups should use the portable `mcpServers` format (`copilot-mcp.json`); for a key there, add `"headers": { "Authorization": "Bearer ${ALLAI_API_KEY}" }`.
