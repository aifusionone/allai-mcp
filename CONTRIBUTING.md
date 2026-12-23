# Contributing

Thanks for helping improve the All AI Data API client configuration and documentation in this repository. This repository holds client configs, specs, integrations, and docs; the server itself is hosted, so there is no server build step.

## Report an issue

- Open a [GitHub issue](https://github.com/aifusionone/allai-mcp/issues/new) and include:
  - the MCP endpoint or REST route you used (for example `https://allai-api.allaihq.workers.dev/mcp`)
  - the tool name and the request you sent (remove any API keys or payment details)
  - what you expected and what happened, plus the client you used (Claude, Cursor, Gemini CLI, etc.)
- Or email **ops@allaiforms.com**.
- Please never post API keys, payment signatures or personal data in an issue.

## Request a tool

Open an issue titled `Tool request: <short name>` and describe the input, the output you need, and a sample use case. Or send the same details to **ops@allaiforms.com**.

## Propose a fix

1. Fork the repository and create a branch.
2. Make a focused change to the README, `TOOLS.md`, client configs, integrations, OpenAPI or Postman files.
3. Run the local validation and test checks:
   ```bash
   node scripts/validate-repo.mjs
   node --test tests/repo.test.mjs
   python3 -m unittest discover -s integrations/langchain -p "test_*.py"
   ```
4. To refresh `TOOLS.md`, `openapi/allai-machines.json`, and `postman/allai-machines.postman_collection.json` from the live catalog, run:
   ```bash
   node scripts/sync-live-catalog.mjs
   ```
5. Open a pull request describing what changed and why.

Small fixes (typos, broken links, outdated counts) are welcome.

## Contact

**ops@allaiforms.com**
