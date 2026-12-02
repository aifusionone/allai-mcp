# Installing allai-api (for Cline and other AI assistants)

allai-api is a hosted remote MCP server. There is nothing to download, build or run locally.

## Cline

Add this to `cline_mcp_settings.json` (Cline > MCP Servers > Configure):

```json
{
  "mcpServers": {
    "allai-api": {
      "type": "streamableHttp",
      "url": "https://allai-api.allaihq.workers.dev/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

No API key is needed to connect. The catalog and workflow tools are free, and the document and calculator tools include 3 free trial calls a day per network (documents marked PREVIEW). For paid calls, buy a one-time credit pack (see README.md) and add a header:

```json
"headers": { "Authorization": "Bearer ak_live_YOUR_KEY" }
```

## Check that it works

Ask the assistant to call `list_paid_tools` (free). It lists the document, invoice and calculator tools with their credit prices.

Support: ops@allaiforms.com
