# Publora conventions

- Personal posts: before a batch, call `account_context` for plan limits and the scheduling horizon, then `list_connections`. Copy `platformId` values verbatim from `list_connections`. Never build or guess an id.
- Agency client work (`company_*` tools): start with `company_list_contexts`, use the exact Account and Workspace ids it returns, and take channel keys verbatim from `company_list_channels`. An employee posting to their own accounts uses the personal tools.
- Show the user the final text, the target accounts and the time, and wait for a yes before you schedule, publish, delete or change dates.
- Send times in ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`) or with an explicit offset. Agency (`company_*`) tools require UTC.
- Instagram, TikTok and YouTube need media before a post can be scheduled.
- Edit an existing post with `update_post` instead of creating a second one.
- If a call hits a plan limit, explain what was blocked and show the `upgradeUrl` only when upgrading would help.
