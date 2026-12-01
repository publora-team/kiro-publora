# Setup and REST API fallback (linkedin-analytics)

## Getting Started

1. **Create account** at [publora.com/register](https://publora.com/register) (free)
2. **Connect LinkedIn** via OAuth in [Publora Dashboard](https://app.publora.com/dashboard)
3. **Get an API key** at [app.publora.com/dashboard/api](https://app.publora.com/dashboard/api). Required for this skill: LinkedIn statistics use the REST API even when Kiro signs in to the MCP server with OAuth. Keep it in the `PUBLORA_API_KEY` environment variable
4. **Connect Kiro to Publora:** this power ships the Publora MCP server (`https://mcp.publora.com/mcp`). Kiro opens a browser sign-in to Publora the first time a Publora tool runs; the MCP tools need no API key.
   - If the user also added Publora by hand in `~/.kiro/settings/mcp.json` or `.kiro/settings/mcp.json`, tell them and ask before changing anything. Never add a second entry or delete credentials on your own.
   - Other agents (Claude Code, Cursor, Codex and others) connect differently: see [client setup](https://docs.publora.com/mcp/client-setup).

## REST API Fallback

If the MCP server is unavailable or returns errors, use the REST API directly:

**Base URL:** `https://api.publora.com/api/v1`

**Authentication:** Use `x-publora-key` header (NOT `Authorization: Bearer`). Keep the key in the `PUBLORA_API_KEY` environment variable and reference it as `$PUBLORA_API_KEY`; never paste the key into the conversation or print it:

```bash
# Get your connected platforms
curl -X GET "https://api.publora.com/api/v1/platform-connections" \
  -H "x-publora-key: $PUBLORA_API_KEY"

# Get post statistics
curl -X POST "https://api.publora.com/api/v1/linkedin-post-statistics" \
  -H "x-publora-key: $PUBLORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platformId": "linkedin-abc123",
    "postedId": "urn:li:share:7123456789012345678",
    "queryTypes": "ALL"
  }'

# Get account statistics
curl -X POST "https://api.publora.com/api/v1/linkedin-account-statistics" \
  -H "x-publora-key: $PUBLORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platformId": "linkedin-abc123",
    "queryTypes": "ALL"
  }'
```

Copy each platform id verbatim from the `/platform-connections` response (MCP: `list_connections`). The format below helps you read an id; never build one.

**Platform ID Format:** `linkedin-{id}` where `{id}` is from `/platform-connections` response.

Example IDs: `linkedin-Tz9W5i6ZYG`, `linkedin-abc123xyz`

📖 **Full API documentation:** [docs.publora.com](https://docs.publora.com)
