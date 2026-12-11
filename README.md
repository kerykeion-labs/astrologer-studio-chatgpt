# Astrologer Studio for ChatGPT

**Bring your birth charts into the conversation.**

> “Which transits come closest to my natal Moon in March?”

Ask about a subject you’ve already saved. Studio calculates the placements and aspects using your chart preferences, and ChatGPT helps you read through the results. You can keep the same subject in focus as you move from a natal placement to a specific transit date.

[Get the plugin package](https://github.com/kerykeion-labs/astrologer-studio-chatgpt/releases/latest/download/astrologer-studio-chatgpt.zip) · [Explore Astrologer Studio](https://www.astrologerstudio.com)

![Albert Einstein’s natal chart in Astrologer Studio, with planetary positions beside the wheel](media/natal-chart.webp)

*The natal wheel in the Studio web app. ChatGPT shows the calculated results and a link to the chart when available.*

## Ask your first question

- **The sky now** · “What’s the Moon doing over Rome right now?” An empty Studio library is enough to get started.
- **One placement, in detail** · “In Mira’s natal chart, what sign and house is her Moon in?”
- **A date on your calendar** · “Show Mira’s closest transits for 14 March 2027 at 10:00 in Rome.”
- **Two charts together** · “Compare Mira and Leo. Which inter-chart aspect is closest to exact?”

Use the names of your own subjects for library questions.

## Connect your Studio account

In a ChatGPT workspace that supports custom plugins, open **Plugins → + → Add custom MCP server**. Name it **Astrologer Studio**, enter `https://api.astrologerstudio.com/api/v1/mcp` and select **OAuth**. Create and install the personal plugin, sign in to Studio and choose which permissions to grant. Start a **Work** chat and select **@Astrologer Studio**.

This setup connects the live tools. The downloadable package pairs them with a guide for reading charts, handling ambiguous names and following up on results. Manage or revoke access in Studio Settings. [ChatGPT setup guide](https://developers.openai.com/plugins/quickstart)

[Studio for Claude](https://github.com/kerykeion-labs/astrologer-studio-claude) · [Support](https://app.astrologerstudio.com/contact) · [Privacy](https://app.astrologerstudio.com/legal?tab=privacy) · [Terms](https://app.astrologerstudio.com/legal?tab=terms)
