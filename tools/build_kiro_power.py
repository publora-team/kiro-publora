#!/usr/bin/env python3
"""Build the Kiro power's skills/ from publora-team/claude-code-publora skills.

Usage: python3 tools/build_kiro_power.py <claude-code-publora>/skills skills VERSION
Drops Claude Code-only fields (allowed-tools with mcp__plugin_* names),
moves version/author into metadata (Agent Skills spec) and rewrites the
agent-connection step of references/setup.md for Kiro.
"""
import re, shutil, sys
from pathlib import Path
import yaml

src, dst, version = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
COMPAT = ("Kiro power with the bundled Publora MCP server (https://mcp.publora.com/mcp, "
          "OAuth sign-in). Requires a Publora account with the target social account "
          "connected; the free Starter plan includes MCP access.")
CONNECT = """{n}. **Connect Kiro to Publora:** this power ships the Publora MCP server (`https://mcp.publora.com/mcp`). Kiro opens a browser sign-in to Publora the first time a Publora tool runs; the MCP tools need no API key.
   - If the user also added Publora by hand in `~/.kiro/settings/mcp.json` or `.kiro/settings/mcp.json`, tell them and ask before changing anything. Never add a second entry or delete credentials on your own.
   - Other agents (Claude Code, Cursor, Codex and others) connect differently: see [client setup](https://docs.publora.com/mcp/client-setup).

"""

class Q(str): pass
yaml.add_representer(Q, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style='"'))

src, dst = src.resolve(), dst.resolve()
if src == dst or src in dst.parents or dst in src.parents:
    sys.exit(f"refusing to build: {src} and {dst} overlap")
if not (src / "x-post" / "SKILL.md").exists():
    sys.exit(f"{src} does not look like the claude-code-publora skills folder")
tmp = dst.with_name(dst.name + ".building")
if tmp.exists():
    shutil.rmtree(tmp)
shutil.copytree(src, tmp)

for skill in sorted(p for p in tmp.iterdir() if p.is_dir()):
    f = skill / "SKILL.md"
    text = f.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = yaml.safe_load(m.group(1))
    new = {"name": Q(fm["name"]), "description": Q(fm["description"]), "license": "MIT",
           "compatibility": Q(COMPAT),
           "metadata": {"author": "Publora <support@publora.com>", "version": Q(version)}}
    body = text[m.end():]
    assert "claude" not in body.lower(), f"Claude-specific text left in {f}"
    f.write_text("---\n" + yaml.dump(new, sort_keys=False, allow_unicode=True, width=10_000) + "---\n" + body)
    setup = skill / "references" / "setup.md"
    if setup.exists():
        s = setup.read_text()
        s2, k = re.subn(r"(\d+)\. \*\*Connect your agent\*\*.*?(?=## REST API)",
                        lambda mm: CONNECT.format(n=mm.group(1)), s, flags=re.S)
        assert k == 1, f"connect step not found in {setup}"
        s2, k = re.subn(r'"scheduledTime": "\d{4}-\d{2}-\d{2}T[\d:]+Z"', '"scheduledTime": "<future time, ISO 8601 UTC>"', s2)
        if k:
            s2 = s2.replace("\n```\n\n**Platform ID", "\n```\n\nPick `scheduledTime` within your plan's scheduling horizon (`account_context` shows it).\n\n**Platform ID", 1)
        s2 = s2.replace("**Platform ID Format", "Copy each platform id verbatim from the `/platform-connections` response (MCP: `list_connections`). The format below helps you read an id; never build one.\n\n**Platform ID Format", 1)
        if skill.name == "linkedin-analytics":
            old = ", only if your agent cannot sign in with OAuth or you will use the REST API fallback below"
            assert old in s2, "linkedin-analytics API key line changed"
            s2 = s2.replace(old, ". Required for this skill: LinkedIn statistics use the REST API even when Kiro signs in to the MCP server with OAuth. Keep it in the `PUBLORA_API_KEY` environment variable")
        setup.write_text(s2)
    for p in skill.rglob("*.md"):
        assert "claude" not in p.read_text().lower() or p.name == "setup.md", f"Claude text in {p}"
if dst.exists():
    shutil.rmtree(dst)
tmp.rename(dst)
print("built", len(list(dst.iterdir())), "skills")
