# Setup and REST API fallback (telegram-post)

## Getting Started

1. **Create account** at [publora.com/register](https://publora.com/register) (free)
2. **Create Telegram bot:**
   - Message [@BotFather](https://t.me/BotFather) on Telegram
   - Send `/newbot` and follow instructions
   - Save the bot token
4. **Add bot to your channel:**
   - Add the bot as **administrator** to your channel/group
   - Grant `can_post_messages` permission
5. **Connect in Publora** at [Dashboard](https://app.publora.com/dashboard) with the bot token and the channel:
   - Public channel: `@username` or `t.me/username`
   - Private channel: its `-100…` chat ID, or the `t.me/c/…` link of any message in it (Copy Link on the message)
   - Invite links (`t.me/+…`) are rejected: the Bot API cannot identify a channel from them
6. **Get an API key** at [app.publora.com/dashboard/api](https://app.publora.com/dashboard/api), only if your agent cannot sign in with OAuth or you will use the REST API fallback below
7. **Connect Kiro to Publora:** this power ships the Publora MCP server (`https://mcp.publora.com/mcp`). Kiro opens a browser sign-in to Publora the first time a Publora tool runs; the MCP tools need no API key.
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

# Create a post
curl -X POST "https://api.publora.com/api/v1/create-post" \
  -H "x-publora-key: $PUBLORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["telegram--1001234567890"],
    "content": "*Announcement*\n\nYour message here",
    "scheduledTime": "<future time, ISO 8601 UTC>"
  }'
```

Pick `scheduledTime` within your plan's scheduling horizon (`account_context` shows it).

Copy each platform id verbatim from the `/platform-connections` response (MCP: `list_connections`). The format below helps you read an id; never build one.

**Platform ID Format:** `telegram-{chat_id}` where `{chat_id}` is the channel/group numeric ID from `/platform-connections`. A bot connection's chat ID is negative (`-100…`), so the ID has a double dash. Copy it verbatim; never rebuild it.

Example IDs: `telegram--1001234567890`, `telegram--1002345678901`

📖 **Full API documentation:** [docs.publora.com](https://docs.publora.com)
