# Astrologer Studio for ChatGPT

Read natal charts, compare two people in synastry, follow transits and check the sky right now in **ChatGPT** or **any harness that supports [Agent Plugins 1.0](https://agent-plugins.org/specification)** with remote MCP (Streamable HTTP) and OAuth.

**Using Claude?** Install [Astrologer Studio for Claude](https://github.com/kerykeion-labs/astrologer-studio-claude) instead. It uses Claude’s native plugin format.

## From a birth chart to the next transit

Start with a placement in a chart you’ve saved. Ask when a moving planet comes closest to that point, then narrow the answer to one date and city. Studio calculates positions with your chart preferences. ChatGPT can explain the result or lay out a timeline.

[Install the plugin](#install-the-plugin) · [Explore Astrologer Studio](https://www.astrologerstudio.com)

![Albert Einstein’s natal chart in Astrologer Studio, with planetary positions beside the wheel](media/natal-chart.webp)

*The natal wheel in the Studio web app. ChatGPT shows the calculated results and a link to the chart when available.*

## Ask your first question

- **No saved subjects** · “Where is the Moon over Rome right now? Include the local time.”
- **Your library** · “Help me read the Sun, Moon and Ascendant in a saved natal chart.”
- **A timeline** · “Which transits come closest to my natal Moon next month?”
- **Synastry** · “Help me choose two saved subjects. Show their three closest cross-chart aspects and whose planet is on each side.”

## Follow one transit

Ask for a table with the date, local time, moving planet, natal point and orb. Then pick one row and ask what the aspect means. The dates and angles come from Studio; the reading is an interpretation. Nothing is saved just by asking.

The **orb** measures how far an aspect is from exact. A trine at 119°40′ has an orb of 0°20′. The closest transit in a date range might still be approaching as the range ends. Ask for the minimum orb before treating that date as an exact crossing. In synastry, a smaller orb means a closer angle, not a higher compatibility score.

## Which permissions do I need?

| Task | Studio permissions |
| --- | --- |
| Current sky, lunar phases and sky events | `sky:calculate` |
| Natal chart or transits at a specific time | `subjects:read` and `charts:calculate` |
| Synastry, composite chart or transit timeline | `subjects:read` and `charts:calculate:advanced` |
| Open a saved calculation | `charts:read` |

No reading requires write access or private notes. Saving a calculation requires `charts:write` and, for personal charts, `subjects:read`.

## Install the plugin

You need an Astrologer Studio account. Choose the setup that matches your app.

### ChatGPT

In a ChatGPT workspace that supports custom plugins, open **Plugins → + → Add custom MCP server**. Name it **Astrologer Studio**, enter `https://api.astrologerstudio.com/api/v1/mcp` and select **OAuth**. Create and install the personal plugin, sign in to Studio and choose which permissions to grant. Start a **Work** chat and select **@Astrologer Studio**.

This connects the live tools only. To include the chart-reading skill, use the full plugin package where ZIP uploads are supported. [ChatGPT setup guide](https://developers.openai.com/plugins/quickstart)

### Codex

Install the plugin to load its skill. Run `codex mcp list` to check for
`astrologer-studio`. If it is missing, add Studio once to your Codex user configuration.

```sh
codex mcp add astrologer-studio --url https://api.astrologerstudio.com/api/v1/mcp --oauth-client-registration dcr
```

If Studio shows `invalid_request` before consent for an existing server,
cancel the pending login and retry with dynamic client registration (DCR).
This registers the local callback with the port Codex has selected.
The following example requests read and calculation access, including synastry and transit timelines. Omit `charts:calculate:advanced` if you only need basic calculations.

```sh
codex mcp login astrologer-studio --oauth-client-registration dcr --scopes profile:read,sky:calculate,charts:calculate,charts:calculate:advanced,subjects:read,charts:read,preferences:read
```

Choose the permissions in Studio. For a minimal check, grant only
`profile:read` and `sky:calculate`. Open a new Codex chat and ask
“Check my Studio permissions and show the Moon over Greenwich.”
Keep authorization URLs and callback codes private.

### Other Agent Plugins harnesses

Import this repository’s root folder or the portable ZIP described below. The harness reads [plugin.json](plugin.json), discovers the [chart-reading skill](skills/astrologer-studio/SKILL.md) and connects to the Studio server in [mcp.json](mcp.json). Sign in through your harness and approve the permissions you need. You can revoke access in Studio Settings.

If your app only supports MCP, connect the server URL above using OAuth. You’ll have access to the calculations, but the app won’t load the bundled skill automatically.

### Download or build the ZIP packages

Get both ZIPs from the [latest release](https://github.com/kerykeion-labs/astrologer-studio-chatgpt/releases/latest) or run `python3 package_plugin.py` from the repository root. No extra dependencies are needed.

- **`astrologer-studio-chatgpt.zip`** — for [ChatGPT submission](https://developers.openai.com/plugins/deploy/submission), including OpenAI’s required public OAuth configuration.
- **`astrologer-studio-agent-plugins.zip`** — for any compatible Agent Plugins 1.0 harness. The portable MCP configuration leaves OAuth discovery to the host.

Both packages include the same skill and connect to the same Studio account. Neither contains credentials.

[Studio for Claude](https://github.com/kerykeion-labs/astrologer-studio-claude) · [Support](https://app.astrologerstudio.com/contact) · [Privacy](https://app.astrologerstudio.com/legal?tab=privacy) · [Terms](https://app.astrologerstudio.com/legal?tab=terms)
