# Desktop Kitten 🐈‍⬛

A pixel-art black cat that lives on your screen: roams anywhere, plays,
sleeps, watches you with its eyes, can be dragged, and does a few small
real file chores. Drawn as a native macOS window (via `pyobjc`).

## What's new in this version

- **Legs actually visible now** - they were being drawn *underneath* the
  body and completely covered up by it. Fixed the draw order and moved
  them to stick out below the body silhouette.
- **Chase mode is easy to stop now** - any click anywhere (not just a
  precise click on a constantly-moving target) turns it off.
- **New shake animation** - a quick head-wiggle, ears flopping, mixed
  into its idle behavior alongside yawning, grooming, and getting curious.
- **Auto-start at login** - `install_autostart.sh` sets the cat to
  launch automatically every time you log in (see below).

## Setup (macOS)

1. `pip3 install pyobjc-framework-Cocoa` (skip if already installed)
2. Put `desktop_pet.py`, `sprites.py`, and `cheatsheet.py` together in
   one folder.
3. Run it:
   ```
   cd /path/to/that/folder
   python3 desktop_pet.py
   ```

## Starting automatically at login

From that same folder:
```
bash install_autostart.sh
```
This starts the cat right away, and sets it to launch automatically at
every future login too - no need to open Terminal again. It figures out
your correct Python path automatically (important - it needs the same
python3 that already has Pillow and pyobjc installed, not a generic one).

Since there's no Terminal window once it's autostarted, check these
files if something seems off:
```
/tmp/desktopkitten.log
/tmp/desktopkitten.err
```

To stop it from autostarting:
```
bash uninstall_autostart.sh
```
(This only removes the autostart - the folder and files stay put.)

## What it does

- **Roams** anywhere on screen, sits, naps, yawns, stretches, grooms
  itself, gets curious, shakes.
- **Reacts to your mouse** - perks up and pounces/paws playfully when
  close, drifts curiously toward it from farther, eyes track the
  cursor live.
- **Chase mode** - right-click menu → toggle it to make the cat
  actively follow your cursor; any click stops it again.
- **Sit mode** - right-click menu → keeps him in place instead of
  roaming, while still reacting to your mouse.
- **Left-click and drag** picks it up; setting it back down triggers a
  stretch. Plain left-click pets it. **Double-click** opens a quick
  menu: put him to sleep, or open the offline coding cheat sheet.
- **Right-click** opens the full menu: cheat sheet, pet, toggle chase
  mode, sit mode, tidy Desktop by file type (moves only, asks first,
  never deletes), find old Downloads, count any folder, open
  Desktop/Downloads in Finder, watch for new files, nap, quit.
- **Auto-naps** after 5 minutes of no mouse movement.

### A note on responsiveness

Dragging/clicking are detected by polling the mouse ~8 times a second
rather than real-time events, since the cat's window deliberately
ignores direct mouse events. Lower `TICK_MS` near the top of
`desktop_pet.py` (e.g. to `80`) for snappier dragging at the cost of
more CPU.

### If it overlaps your Dock or menu bar

Adjust `TOP_MARGIN` / `BOTTOM_MARGIN` near the top of `desktop_pet.py`.

### Known limitation

Shows up as a running `python3` process in your Dock while active.
