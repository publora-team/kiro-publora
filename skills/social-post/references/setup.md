# Setup and REST API fallback (social-post)

## Getting Started

1. **Create account** at [publora.com/register](https://publora.com/register) (free)
2. **Connect platforms** via OAuth in [Publora Dashboard](https://app.publora.com/dashboard):
   - **YouTube**: Google OAuth (requires YouTube channel)
   - **Facebook**: Facebook OAuth (Pages only, not personal profiles)
   - **Mastodon**: OAuth (mastodon.social instance)
3. **Get an API key** at [app.publora.com/dashboard/api](https://app.publora.com/dashboard/api), only if your agent cannot sign in with OAuth or you will use the REST API fallback below
4. **Connect Kiro to Publora:** this power ships the Publora MCP server (`https://mcp.publora.com/mcp`). Kiro opens a browser sign-in to Publora the first time a Publora tool runs; the MCP tools need no API key.
   - If the user also added Publora by hand in `~/.kiro/settings/mcp.json` or `.kiro/settings/mcp.json`, tell them and ask before changing anything. Never add a second entry or delete credentials on your own.
   - Other agents (Claude Code, Cursor, Codex and others) connect differently: see [client setup](https://docs.publora.com/mcp/client-setup).

## REST API Fallback

If MCP is unavailable, use the REST API directly:

**Base URL:** `https://api.publora.com/api/v1`

**Authentication:** `x-publora-key` header

```bash
# Get connected platforms
curl -X GET "https://api.publora.com/api/v1/platform-connections" \
  -H "x-publora-key: $PUBLORA_API_KEY"

# Create a post
curl -X POST "https://api.publora.com/api/v1/create-post" \
  -H "x-publora-key: $PUBLORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["youtube-UCxxx", "facebook-123456", "mastodon-789"],
    "content": "Your post content",
    "scheduledTime": "<future time, ISO 8601 UTC>"
  }'
```

Pick `scheduledTime` within your plan's scheduling horizon (`account_context` shows it).

Copy each platform id verbatim from the `/platform-connections` response (MCP: `list_connections`). The format below helps you read an id; never build one.

**Platform ID Formats:**
- YouTube: `youtube-{channel_id}` (e.g., `youtube-UCxxx`)
- Facebook: `facebook-{page_id}` (e.g., `facebook-112233445566`)
- Mastodon: `mastodon-{id}` (e.g., `mastodon-456`)

📖 **Docs:** [docs.publora.com](https://docs.publora.com)

---
