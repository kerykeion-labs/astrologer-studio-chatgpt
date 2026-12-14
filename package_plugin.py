"""Build the portable Agent Plugins package and the ChatGPT submission ZIP."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
FILES = (
    'plugin.json',
    'skills/astrologer-studio/SKILL.md',
    'assets/studio.png',
    'media/natal-chart.webp',
    'README.md',
    'LICENSE',
)


def package(target: str, mcp: dict) -> None:
    """Keep the manifest at the ZIP root and exclude unrelated local files."""
    with ZipFile(ROOT / f'astrologer-studio-{target}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in FILES:
            archive.write(ROOT / path, path)
        archive.writestr('mcp.json', json.dumps(mcp, indent=2) + '\n')


if __name__ == '__main__':
    config = json.loads((ROOT / 'mcp.json').read_text(encoding='utf-8'))
    package('agent-plugins', config)

    # OpenAI requires this server extension for submission. The portable
    # Agent Plugins 1.0 MCP schema does not allow extra server properties.
    config['mcpServers']['astrologer-studio']['extensions'] = {
        'com.openai': {
            'auth': {
                'type': 'oauth',
                'authorizationUrl': 'https://api.astrologerstudio.com/api/v1/oauth/authorize',
                'tokenUrl': 'https://api.astrologerstudio.com/api/v1/oauth/token',
                'client': {'mode': 'cimd'},
            }
        }
    }
    package('chatgpt', config)
