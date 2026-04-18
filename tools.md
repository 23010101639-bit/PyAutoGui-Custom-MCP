## Movement
 - moveTo(x, y, duration=0) → Move mouse to coordinates

## Dragging
 - dragTo(x, y, duration=0, button='left')

## Clicking
 - click(x=None, y=None, clicks=1, interval=0, button='left')
 - doubleClick()
 - tripleClick()
 - rightClick()
 - middleClick()

## Mouse Button Control
- mouseDown(x=None, y=None, button='left')
- mouseUp(x=None, y=None, button='left')

## scroll(clicks)
- hscroll(clicks) (horizontal scroll)
- vscroll(clicks) (vertical scroll)

## Position & Info
- position() → current mouse position
- size() → screen resolution

## Typing
 - write(text, interval=0)

## Key Pressing
 - press(key)
 - keyDown(key)
 - keyUp(key)

## Shortcuts
 - hotkey('ctrl', 'c') → combo keys

## Screenshots
 - screenshot(imageFilename=None, region=None)

## Pixel Matching
 - pixel(x, y)
 - pixelMatchesColor(x, y, (r,g,b))

## Timing & Control
 - sleep(seconds) (via time module)
 - PAUSE → global delay between actions
 - FAILSAFE → move mouse to corner to stop script

## Window / Screen Helpers
 - center(region) → get center of box
