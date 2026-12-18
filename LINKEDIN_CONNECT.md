# LinkedIn Connect (MCP)

This repository ships a project-level MCP configuration (`.mcp.json`) that adds the
open-source [LinkedIn MCP Server](https://github.com/stickerdaniel/linkedin-mcp-server)
(Apache-2.0) to Claude Code, Cursor, or any other MCP client opened in this folder.

It lets the AI assistant use your own LinkedIn session to, for example:

- send a connection request (with an optional note) to a team member or lecturer — `connect_with_person`
- read profiles — `get_person_profile`, `get_my_profile`
- find people or companies — `search_people`, `search_companies`
- message contacts — `send_message`, `reply_to_conversation`
- browse/search jobs and posts — `search_jobs`, `get_feed`, `search_posts`

> Independent open-source project, not affiliated with LinkedIn or Microsoft.
> It drives a real browser with your account, so use it sparingly and in line with
> LinkedIn's User Agreement.

## Setup

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. (Optional, recommended) sign in once up front:

   ```bash
   uvx mcp-server-linkedin@4.33.0 --login
   ```

   A browser window opens; log in to LinkedIn. The session is saved under
   `~/.linkedin-mcp/` on your machine (never in this repo).
   Without this step, the first tool call reuses a session from a signed-in local
   Chrome/Edge/Brave, or opens the login window itself.
3. Open this folder in Claude Code (`claude`) and approve the `linkedin` MCP server
   when prompted. Check it with `/mcp`.

## Example prompts

```text
Send a LinkedIn connection request to <profile URL> with the note
"Hi, we worked together on the Conveyor Belt Emergency Stop project at Hochschule Harz."
```

```text
Show me my LinkedIn profile headline and suggest how to mention this project.
```

`send_message` has its own confirmation step (`confirm_send`). `connect_with_person` does not:
it sends as soon as it runs. It is marked as a destructive tool, so Claude Code asks you to
approve each call unless you have allowed it permanently. Read the prompt before approving.

## Updating

The version is pinned (`4.33.0`) for reproducibility. LinkedIn changes its pages often;
if tools start failing, bump the version in `.mcp.json`, or use
`mcp-server-linkedin@latest` for automatic updates.

## Sign out

```bash
uvx mcp-server-linkedin@4.33.0 --logout
```
