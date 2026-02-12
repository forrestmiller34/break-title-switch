"""
OBS Ticker Cycler
Press a hotkey to cycle through your stream break messages.
OBS reads the output file and updates the scrolling text automatically.
"""

import keyboard

# =============================================
#   PASTE YOUR BREAK MESSAGES BELOW
#   One message per line, inside quotes.
#   Add or remove as many as you need.
# =============================================

MESSAGES = [
    "Next break: 8:30 PM — Snack break!",
    "Next break: 9:15 PM — Stretch break",
    "Next break: 10:00 PM — Final break before late night grind",
    # Add more messages here...
]

# =============================================
#   SETTINGS (change these if you want)
# =============================================

# File that OBS reads from (must match what you set in OBS)
OUTPUT_FILE = r"C:\obs-ticker.txt"

# Hotkey to go to the NEXT break message
NEXT_HOTKEY = "ctrl+shift+t"

# Hotkey to go to the PREVIOUS break message (in case you skip one by accident)
BACK_HOTKEY = "ctrl+shift+r"

# =============================================
#   DON'T EDIT BELOW THIS LINE
# =============================================

index = -1


def write_current():
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(MESSAGES[index])
    print(f"  [{index + 1}/{len(MESSAGES)}]  {MESSAGES[index]}")


def cycle_next():
    global index
    index = (index + 1) % len(MESSAGES)
    write_current()


def cycle_back():
    global index
    index = (index - 1) % len(MESSAGES)
    write_current()


if __name__ == "__main__":
    if not MESSAGES:
        print("ERROR: No messages found! Edit ticker.py and add your break messages.")
        input("Press Enter to close...")
        exit()

    # Load first message on launch
    cycle_next()

    keyboard.add_hotkey(NEXT_HOTKEY, cycle_next)
    keyboard.add_hotkey(BACK_HOTKEY, cycle_back)

    print()
    print("=================================")
    print("  OBS Ticker Cycler is running!")
    print("=================================")
    print(f"  Next break:  {NEXT_HOTKEY}")
    print(f"  Prev break:  {BACK_HOTKEY}")
    print(f"  Output file: {OUTPUT_FILE}")
    print(f"  Messages:    {len(MESSAGES)}")
    print()
    print("Minimize this window and leave it running.")
    print("Press Ctrl+C to stop.")
    print()

    try:
        keyboard.wait()
    except KeyboardInterrupt:
        print("\nStopped.")
