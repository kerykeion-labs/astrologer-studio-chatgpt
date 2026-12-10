<img src="assets/studio.png" alt="Astrologer Studio monogram" width="56" height="56">

# Astrologer Studio for ChatGPT

**“Which transits come closest to my natal Moon this month?”**

Ask in ChatGPT and let Astrologer Studio calculate the answer from the birth chart in your library. Follow up about an exact date, compare two subjects, or open the chart in Studio to inspect the wheel. Your saved birth details and calculation preferences carry into each reading.

![Albert Einstein's natal chart in Astrologer Studio, with planetary positions beside the wheel](media/natal-chart.webp)

*Albert Einstein’s natal chart, shown in the Studio web app. Inside ChatGPT, the plugin returns calculated data and a link to Studio when available.*

## Try it in ChatGPT

You need an Astrologer Studio account. To try the live connector in a ChatGPT workspace that supports custom plugins:

1. In ChatGPT, open **Plugins → + → Add custom MCP server**.
2. Give it the name **Astrologer Studio**, enter `https://api.astrologerstudio.com/api/v1/mcp`, and choose **OAuth**.
3. Create and install the personal plugin. Connect your Studio account and choose what it can access.
4. Start a **Work** chat, select **@Astrologer Studio**, and ask “Show me the sky over Rome right now.” You can try this with an empty library.

The personal connection gives you the live tools. The versioned plugin package also includes the Studio guide for choosing calculations, resolving ambiguous subjects and reading the results. [Download the plugin ZIP](https://github.com/kerykeion-labs/astrologer-studio-chatgpt/releases/latest/download/astrologer-studio-chatgpt.zip) · [ChatGPT setup guide](https://developers.openai.com/plugins/quickstart)

## Three questions to try

- **Natal chart** — “Open Mira’s saved chart. What sign and house is her Moon in?”
- **Transits** — “Which aspects are closest to exact for Mira on 14 March 2027 at 10:00 in Rome?”
- **Synastry** — “Compare Mira and Leo. Which planets form the closest aspects between their charts?”

Use the names of your own saved subjects. Studio calculates the positions, aspects and dates. ChatGPT can then explain the results in the language you use. You control access to your library and can revoke the connection in Studio Settings.

[Astrologer Studio](https://www.astrologerstudio.com) · [Studio for Claude](https://github.com/kerykeion-labs/astrologer-studio-claude) · [Support](https://app.astrologerstudio.com/contact) · [Privacy](https://app.astrologerstudio.com/legal?tab=privacy) · [Terms](https://app.astrologerstudio.com/legal?tab=terms)
