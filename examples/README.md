# Client examples

- `cursor-mcp.json`: put in `.cursor/mcp.json` (or global Cursor MCP settings).
- `vscode-mcp.json`: put in `.vscode/mcp.json`; VS Code prompts for the key.
- `claude-desktop-config.json`: Claude Desktop through `mcp-remote`. Claude.ai and Claude Desktop can also add the URL directly as a custom connector.
- Claude Code: `claude mcp add --transport http allai-api https://allai-api.allaihq.workers.dev/mcp --header "Authorization: Bearer ak_live_YOUR_KEY"`

Replace `ak_live_YOUR_KEY` with your key, or remove the header to use only free tools and the daily trial.
