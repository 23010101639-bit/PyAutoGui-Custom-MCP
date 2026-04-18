from __future__ import annotations

import time
from typing import Literal

import pyautogui
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("pyautogui-mcp-server")

MouseButton = Literal["left", "middle", "right"]


def _parse_region(region: list[int] | tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    if len(region) != 4:
        raise ValueError("region must contain exactly 4 integers: [left, top, width, height]")
    left, top, width, height = region
    return int(left), int(top), int(width), int(height)


def _parse_rgb(color: list[int] | tuple[int, int, int]) -> tuple[int, int, int]:
    if len(color) != 3:
        raise ValueError("color must contain exactly 3 integers: [r, g, b]")
    r, g, b = color
    return int(r), int(g), int(b)


@mcp.tool()
def moveTo(x: int, y: int, duration: float = 0.0) -> dict:
    """Move mouse to screen coordinates."""
    pyautogui.moveTo(int(x), int(y), duration=float(duration))
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def dragTo(x: int, y: int, duration: float = 0.0, button: MouseButton = "left") -> dict:
    """Drag mouse pointer to coordinates using the selected button."""
    pyautogui.dragTo(int(x), int(y), duration=float(duration), button=button)
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def click(
    x: int | None = None,
    y: int | None = None,
    clicks: int = 1,
    interval: float = 0.0,
    button: MouseButton = "left",
) -> dict:
    """Click mouse button at optional coordinates."""
    pyautogui.click(x=x, y=y, clicks=int(clicks), interval=float(interval), button=button)
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def doubleClick() -> dict:
    """Double click at current mouse position."""
    pyautogui.doubleClick()
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def tripleClick() -> dict:
    """Triple click at current mouse position."""
    pyautogui.tripleClick()
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def rightClick() -> dict:
    """Right click at current mouse position."""
    pyautogui.rightClick()
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def middleClick() -> dict:
    """Middle click at current mouse position."""
    pyautogui.middleClick()
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def mouseDown(x: int | None = None, y: int | None = None, button: MouseButton = "left") -> dict:
    """Press and hold a mouse button at optional coordinates."""
    pyautogui.mouseDown(x=x, y=y, button=button)
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def mouseUp(x: int | None = None, y: int | None = None, button: MouseButton = "left") -> dict:
    """Release a mouse button at optional coordinates."""
    pyautogui.mouseUp(x=x, y=y, button=button)
    pos = pyautogui.position()
    return {"ok": True, "position": {"x": int(pos.x), "y": int(pos.y)}}


@mcp.tool()
def scroll(clicks: int) -> dict:
    """Scroll vertically by click amount (positive or negative)."""
    pyautogui.scroll(int(clicks))
    return {"ok": True, "clicks": int(clicks)}


@mcp.tool()
def hscroll(clicks: int) -> dict:
    """Scroll horizontally by click amount (positive or negative)."""
    pyautogui.hscroll(int(clicks))
    return {"ok": True, "clicks": int(clicks)}


@mcp.tool()
def vscroll(clicks: int) -> dict:
    """Scroll vertically by click amount (positive or negative)."""
    pyautogui.vscroll(int(clicks))
    return {"ok": True, "clicks": int(clicks)}


@mcp.tool()
def position() -> dict:
    """Get current mouse coordinates."""
    pos = pyautogui.position()
    return {"x": int(pos.x), "y": int(pos.y)}


@mcp.tool()
def size() -> dict:
    """Get primary screen resolution."""
    screen = pyautogui.size()
    return {"width": int(screen.width), "height": int(screen.height)}


@mcp.tool()
def write(text: str, interval: float = 0.0) -> dict:
    """Type text using keyboard events."""
    pyautogui.write(text, interval=float(interval))
    return {"ok": True, "length": len(text)}


@mcp.tool()
def press(key: str | list[str], presses: int = 1, interval: float = 0.0) -> dict:
    """Press key or list of keys."""
    pyautogui.press(key, presses=int(presses), interval=float(interval))
    return {"ok": True}


@mcp.tool()
def keyDown(key: str) -> dict:
    """Hold a key down."""
    pyautogui.keyDown(key)
    return {"ok": True}


@mcp.tool()
def keyUp(key: str) -> dict:
    """Release a held key."""
    pyautogui.keyUp(key)
    return {"ok": True}


@mcp.tool()
def hotkey(keys: list[str], interval: float = 0.0) -> dict:
    """Press a combination of keys in order, then release in reverse order."""
    if not keys:
        raise ValueError("keys must contain at least one key")
    pyautogui.hotkey(*keys, interval=float(interval))
    return {"ok": True, "keys": keys}


@mcp.tool()
def screenshot(imageFilename: str | None = None, region: list[int] | None = None) -> dict:
    """Take screenshot, optionally save to a file, and return metadata."""
    region_tuple = _parse_region(region) if region is not None else None
    image = pyautogui.screenshot(imageFilename=imageFilename, region=region_tuple)
    result = {
        "ok": True,
        "width": int(image.width),
        "height": int(image.height),
        "mode": str(image.mode),
    }
    if imageFilename:
        result["saved_to"] = imageFilename
    return result


@mcp.tool()
def pixel(x: int, y: int) -> dict:
    """Get RGB color of a single screen pixel."""
    color = pyautogui.pixel(int(x), int(y))
    return {"r": int(color[0]), "g": int(color[1]), "b": int(color[2])}


@mcp.tool()
def pixelMatchesColor(x: int, y: int, color: list[int], tolerance: int = 0) -> dict:
    """Check whether pixel color matches expected RGB within tolerance."""
    rgb = _parse_rgb(color)
    matches = pyautogui.pixelMatchesColor(int(x), int(y), rgb, tolerance=int(tolerance))
    return {"matches": bool(matches)}


@mcp.tool()
def sleep(seconds: float) -> dict:
    """Pause execution for the specified number of seconds."""
    time.sleep(float(seconds))
    return {"ok": True, "slept_seconds": float(seconds)}


@mcp.tool()
def setPause(seconds: float) -> dict:
    """Set global PyAutoGUI pause after each action."""
    pyautogui.PAUSE = float(seconds)
    return {"ok": True, "pause": float(pyautogui.PAUSE)}


@mcp.tool()
def getPause() -> dict:
    """Get current global PyAutoGUI pause value."""
    return {"pause": float(pyautogui.PAUSE)}


@mcp.tool()
def setFailSafe(enabled: bool) -> dict:
    """Enable or disable PyAutoGUI failsafe corner abort behavior."""
    pyautogui.FAILSAFE = bool(enabled)
    return {"ok": True, "failsafe": bool(pyautogui.FAILSAFE)}


@mcp.tool()
def getFailSafe() -> dict:
    """Get current PyAutoGUI failsafe setting."""
    return {"failsafe": bool(pyautogui.FAILSAFE)}


@mcp.tool()
def center(region: list[int]) -> dict:
    """Get center point of a region [left, top, width, height]."""
    region_tuple = _parse_region(region)
    point = pyautogui.center(region_tuple)
    return {"x": int(point.x), "y": int(point.y)}


if __name__ == "__main__":
    print("Starting PyAutoGUI MCP server...")
    mcp.run(transport="stdio")
