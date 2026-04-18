# PyAutoGUI MCP Server (FastMCP)

This project exposes common PyAutoGUI functions as MCP tools using FastMCP.

## Included Tools

- `moveTo`
- `dragTo`
- `click`
- `doubleClick`
- `tripleClick`
- `rightClick`
- `middleClick`
- `mouseDown`
- `mouseUp`
- `scroll`
- `hscroll`
- `vscroll`
- `position`
- `size`
- `write`
- `press`
- `keyDown`
- `keyUp`
- `hotkey`
- `screenshot`
- `pixel`
- `pixelMatchesColor`
- `sleep`
- `setPause`
- `getPause`
- `setFailSafe`
- `getFailSafe`
- `center`

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Server

```bash
python server.py
```

The server runs over stdio and is ready to be configured in an MCP client.

## Example MCP Client Command

Use this command in your MCP client configuration:

```json
{
  "command": "python",
  "args": ["d:/projects/PyAutoGuI/server.py"]
}
```

## Notes

- PyAutoGUI automation controls your real mouse and keyboard.
- Keep `FAILSAFE` enabled unless you explicitly need to disable it.
- By default, moving mouse to the top-left corner can abort actions when failsafe is enabled.
