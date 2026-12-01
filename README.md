# Publora power for Kiro

Draft, schedule and publish social posts from [Kiro](https://kiro.dev) to LinkedIn, X, Instagram, Threads, TikTok, YouTube, Facebook, Bluesky, Mastodon and Telegram.

The power is built in the [Agent Plugins](https://agent-plugins.org) format. It connects Kiro to the hosted [Publora](https://publora.com) MCP server at `https://mcp.publora.com/mcp` and adds 9 skills: a multi-network posting skill, one skill each for LinkedIn, X, Instagram, Threads, TikTok, Bluesky and Telegram, and LinkedIn analytics.

## Install

In Kiro, open the Powers panel, choose **Add Custom Power**, then **Import power from GitHub**, and paste:

```text
https://github.com/publora-team/kiro-publora
```

The first time a Publora tool runs, Kiro opens a browser sign-in to Publora. There is no API key to paste.

## Requirements

- A Publora account with at least one social account connected in the [dashboard](https://app.publora.com).
- The free Starter plan includes MCP access: 15 posts a month and 3 connected social accounts, with up to 3 scheduled posts at a time, up to 7 days ahead. Every network except X is supported on Starter.
- Pro is priced per connected account, from $5.99 per account a month. Agency starts at $59 a month. Details: [publora.com/pricing](https://publora.com/pricing)

## What is inside

| Path | What it does |
| --- | --- |
| `plugin.json` | Manifest and activation keywords |
| `mcp.json` | The Publora MCP server (73 tools, 29 of them read-only) |
| `dev.kiro/INSTRUCTIONS.md` | Overview Kiro reads when the power activates |
| `dev.kiro/steering/` | Standing rules: confirm before publishing, copy account ids verbatim, UTC times |
| `skills/` | `social-post`, `linkedin-post`, `linkedin-analytics`, `x-post`, `instagram-post`, `threads-post`, `tiktok-post`, `bluesky-post`, `telegram-post` |

## Actions that change things

Some tools act outside the editor: they publish posts publicly, delete posts and media, disconnect social accounts, email invitations, change workspace access, transfer account ownership and create, change or revoke webhooks. Ask for these actions explicitly and check the target account or workspace before you confirm. The steering file tells the agent to show you the post and wait for a yes before it schedules, publishes or deletes anything.

## Data and network

- Network: `https://mcp.publora.com/mcp`, plus `https://api.publora.com` when a skill uses the REST API fallback with your `PUBLORA_API_KEY`
- Publora stores your posts, media and connected accounts as described in its [privacy policy](https://publora.com/privacy)

## Links

- MCP client setup: [docs.publora.com/mcp/client-setup](https://docs.publora.com/mcp/client-setup)
- Source skills: [github.com/publora/skills](https://github.com/publora/skills)
- Support: <support@publora.com>

## License

MIT for the files in this repository. The Publora name and logo belong to Publora.
