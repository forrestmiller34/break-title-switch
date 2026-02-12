![Demo](demo.gif)


# OBS Ticker Cycler

A tiny tool that lets you cycle through scrolling break messages on your stream with a single hotkey press. No OBS plugin needed — just a Python script and a text file.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green)

## What It Does

You press **Ctrl+Shift+T** and your scrolling stream ticker instantly switches to the next break message. That's it. If you go too far, **Ctrl+Shift+R** goes back one.

## Requirements

- **Windows** (tested on 10/11)
- **Python 3.7+** — [Download here](https://www.python.org/downloads/) if you don't have it
- **OBS Studio**

## Setup (5 minutes)

### Step 1 — Install Python (skip if you already have it)

1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest version
2. **IMPORTANT:** During install, check the box that says **"Add Python to PATH"**
3. Click Install

### Step 2 — Install the keyboard library

1. Open **Command Prompt** (search "cmd" in the Start menu)
2. Type this and press Enter:

```
pip install keyboard
```

3. Wait for it to finish. You should see "Successfully installed"

### Step 3 — Add your break messages

1. Open `ticker.py` in any text editor (Notepad works fine)
2. Find the `MESSAGES` section near the top:

```python
MESSAGES = [
    "Next break: 8:30 PM — Snack break!",
    "Next break: 9:15 PM — Stretch break",
    "Next break: 10:00 PM — Final break before late night grind",
]
```

3. Replace the example messages with your own. Keep each message inside quotes with a comma after it
4. Save the file

### Step 4 — Set up OBS

1. In OBS, add a **Text (GDI+)** source (or select your existing ticker text source)
2. Check **"Read from file"**
3. Browse to `C:\obs-ticker.txt`
4. To make it scroll, click the source → **Filters** → **+** → **Scroll** → set a horizontal speed (try 50-100)

### Step 5 — Run it

1. Double-click `ticker.py` — a black terminal window will open
2. **Leave it running in the background** (minimize it)
3. Press **Ctrl+Shift+T** to cycle to the next break message
4. Press **Ctrl+Shift+R** to go back one

The terminal window shows you which message is currently active so you always know where you are.

## Customization

All settings are at the top of `ticker.py`:

| Setting | Default | What it does |
|---|---|---|
| `MESSAGES` | Example messages | Your break messages in order |
| `OUTPUT_FILE` | `C:\obs-ticker.txt` | The file OBS reads from |
| `NEXT_HOTKEY` | `ctrl+shift+t` | Hotkey to go to the next message |
| `BACK_HOTKEY` | `ctrl+shift+r` | Hotkey to go back one message |

### Changing hotkeys

Replace the hotkey string with any combo you want. Examples:

- `"f9"` — just the F9 key
- `"ctrl+shift+t"` — Ctrl + Shift + T
- `"alt+1"` — Alt + 1

### Changing the output file location

If you want the file somewhere else, change the `OUTPUT_FILE` path. Just make sure OBS is pointed to the same file.

## Troubleshooting

**"pip is not recognized"**
→ Python wasn't added to PATH during install. Reinstall Python and check the "Add to PATH" box.

**"No module named keyboard"**
→ Run `pip install keyboard` again in Command Prompt.

**Script closes immediately when I double-click it**
→ Open Command Prompt, navigate to the folder (`cd path\to\folder`), and run `python ticker.py` to see the error message.

**OBS text isn't updating**
→ Make sure OBS is set to "Read from file" and the file path matches `OUTPUT_FILE` in the script.

**Hotkey doesn't work**
→ The `keyboard` library needs the script to run as **Administrator** on some systems. Right-click `ticker.py` → Run as administrator.

## License

MIT — do whatever you want with it.
