# OBS Ticker Cycler — Full Setup Guide for Breakers

This guide assumes you've never touched Python or code before. You know OBS. That's all you need. Follow every step exactly and you'll be up and running in about 10 minutes.

---

## What This Tool Does

You know how you have scrolling text at the bottom of your stream showing what break is happening? Right now you probably double-click the text source, delete the old text, type the new break, and hit OK. Every. Single. Time.

This tool lets you **press one hotkey** and the scrolling text automatically switches to the next break. You load all your breaks before the stream starts, then just tap a key between breaks. Done.

---

## How It Works (Plain English)

There are two pieces:

1. **A small program** (`ticker.py`) that runs in the background on your computer. You paste all of tonight's breaks into it before you go live.
2. **A text file** (`obs-ticker.txt`) that sits on your C: drive. OBS reads this file and displays whatever is inside it as your scrolling text.

When you press the hotkey, the program writes the next break into the text file. OBS sees the file changed and updates the ticker on stream. You never have to open the text file or edit it yourself — the program handles everything.

Think of it this way:
- The program is a remote control
- The text file is the TV screen
- OBS is the cable box reading the screen
- You just press the button

---

## Step 1: Install Python

Python is a programming language. You don't need to learn it — you just need it installed so the tool can run.

1. Open your web browser
2. Go to **https://www.python.org/downloads/**
3. Click the big yellow **"Download Python"** button
4. Open the file it downloads (it'll be called something like `python-3.xx.x-amd64.exe`)
5. **⚠️ STOP — THIS IS THE MOST IMPORTANT STEP ⚠️**
6. At the bottom of the installer window, there's a checkbox that says **"Add python.exe to PATH"**
7. **CHECK THAT BOX.** If you miss this, nothing else will work.
8. Now click **"Install Now"**
9. Wait for it to finish, then close the installer

### How to verify it worked:

1. Press the **Windows key** on your keyboard
2. Type **cmd** and press Enter (this opens Command Prompt — a black window)
3. Type `python --version` and press Enter
4. You should see something like `Python 3.12.x`
5. If you see an error instead, go back and reinstall Python — make sure you check the PATH box

---

## Step 2: Install the Keyboard Library

The tool needs one add-on to detect your hotkey presses. You install it with one command.

1. Open **Command Prompt** (press Windows key, type **cmd**, press Enter)
2. Type this exactly and press Enter:

```
pip install keyboard
```

3. Wait a few seconds. You'll see some text scrolling by.
4. When it's done, you should see the words **"Successfully installed keyboard"** somewhere in the output.

### If you see "pip is not recognized":

This means Python wasn't added to PATH. Go back to Step 1 and reinstall Python, making sure you check the "Add to PATH" box.

---

## Step 3: Download the Tool

1. Download the `ticker.py` file from this repo (click on it, then click the download/raw button)
2. Put it somewhere easy to find — like your Desktop or a folder called `StreamTools`
3. Remember where you put it

---

## Step 4: Add Your Breaks

This is the part you'll do before every stream (or whenever your break lineup changes).

1. **Right-click** on `ticker.py`
2. Click **"Open with"**
3. Choose **Notepad** (or any text editor you like)
4. Near the top of the file, you'll see this section:

```python
MESSAGES = [
    "Next break: 8:30 PM — Snack break!",
    "Next break: 9:15 PM — Stretch break",
    "Next break: 10:00 PM — Final break before late night grind",
    # Add more messages here...
]
```

5. **Delete the example lines** between the `[` and `]` brackets
6. **Type your breaks**, one per line, following this format:

```python
MESSAGES = [
    "NOW BREAKING: 2024 Topps Chrome Hobby Box — Spots $25",
    "NOW BREAKING: 2024 Panini Prizm Blaster — Random Teams $10",
    "NOW BREAKING: 2023 Bowman Draft Jumbo — Pick Your Team $15",
    "NOW BREAKING: 2024 Donruss Football Hobby — Spots $20",
]
```

### Rules for adding breaks:

- Every message **must** be wrapped in quotes (`"like this"`)
- Every line **must** have a comma at the end (after the closing quote)
- Don't delete the `[` at the start or the `]` at the end
- You can have as many breaks as you want — 5, 10, 30, whatever
- The order you list them is the order they'll cycle through

### Common mistakes:

| ❌ Wrong | ✅ Right |
|---|---|
| `NOW BREAKING: Topps Chrome` | `"NOW BREAKING: Topps Chrome",` |
| `"NOW BREAKING: Topps Chrome"` (no comma) | `"NOW BREAKING: Topps Chrome",` |
| Using curly quotes "like this" | Using straight quotes "like this" |

If you use Notepad you'll get straight quotes automatically. If you paste from your phone or a Google Doc, the quotes might be curly — just delete them and retype them in Notepad.

7. **Save the file** (Ctrl+S)

---

## Step 5: Set Up OBS

You probably already have a scrolling text source. If so, you just need to point it at the file. If not, here's how to create one from scratch.

### If you're creating a new text source:

1. In OBS, go to the scene where you want the ticker
2. In the **Sources** panel, click the **+** button
3. Choose **Text (GDI+)**
4. Name it whatever you want (like "Break Ticker")
5. Click OK

### Point it at the file:

1. In the text source properties window, check the box that says **"Read from file"**
2. Click **Browse**
3. Navigate to **C:\\** (your C: drive, the top level)
4. You might not see `obs-ticker.txt` yet — that's fine. In the filename field at the bottom, type `obs-ticker.txt` and click Open
5. Click OK

The text might be blank right now. That's normal — the file gets created when you run the tool for the first time.

### Add the scroll effect:

1. Click on your text source in the Sources panel
2. Click **Filters** (above the sources list, or right-click → Filters)
3. Click the **+** button under Effect Filters
4. Choose **Scroll**
5. Set **Horizontal Speed** to somewhere between **50 and 100** (experiment with what looks good)
6. Make sure **Vertical Speed** is **0**
7. Click **Close**

### Style the text:

While you're in the text source properties, set your font, size, and color to match your stream overlay. This is all standard OBS stuff you probably already know.

---

## Step 6: Run the Tool

1. **Double-click** `ticker.py`
2. A black terminal window will open that looks like this:

```
  [1/4]  NOW BREAKING: 2024 Topps Chrome Hobby Box — Spots $25

=================================
  OBS Ticker Cycler is running!
=================================
  Next break:  ctrl+shift+t
  Prev break:  ctrl+shift+r
  Output file: C:\obs-ticker.txt
  Messages:    4

Minimize this window and leave it running.
Press Ctrl+C to stop.
```

3. **Minimize this window** — don't close it! It needs to stay running in the background.
4. Your OBS ticker should now show the first break message.

---

## Step 7: Use It During Your Stream

- Press **Ctrl+Shift+T** → ticker switches to the next break
- Press **Ctrl+Shift+R** → ticker goes back to the previous break (if you skipped one by accident or a break sold out)

That's it. One press, instant update on stream.

The terminal window will show you which break is currently displayed so you can keep track:

```
  [1/4]  NOW BREAKING: 2024 Topps Chrome Hobby Box — Spots $25
  [2/4]  NOW BREAKING: 2024 Panini Prizm Blaster — Random Teams $10
  [3/4]  NOW BREAKING: 2023 Bowman Draft Jumbo — Pick Your Team $15
```

When you reach the last break and press the hotkey again, it loops back to the first one.

---

## Before Every Stream — Your Checklist

1. ✅ Open `ticker.py` in Notepad
2. ✅ Update the MESSAGES list with tonight's breaks
3. ✅ Save the file
4. ✅ Double-click `ticker.py` to start it
5. ✅ Minimize the black window
6. ✅ Open OBS and go live
7. ✅ Press Ctrl+Shift+T between breaks

---

## Changing the Hotkeys

If Ctrl+Shift+T conflicts with something else you use, you can change it.

1. Open `ticker.py` in Notepad
2. Find these lines:

```python
NEXT_HOTKEY = "ctrl+shift+t"
BACK_HOTKEY = "ctrl+shift+r"
```

3. Change them to whatever you want. Examples:
   - `"f9"` — just the F9 key
   - `"ctrl+alt+n"` — Ctrl + Alt + N
   - `"shift+f1"` — Shift + F1

4. Save the file. Next time you run the tool it'll use the new hotkeys.

---

## Changing the File Location

By default the tool writes to `C:\obs-ticker.txt`. If you want it somewhere else:

1. Open `ticker.py` in Notepad
2. Find this line:

```python
OUTPUT_FILE = r"C:\obs-ticker.txt"
```

3. Change the path to wherever you want, for example:

```python
OUTPUT_FILE = r"C:\Users\YourName\Desktop\obs-ticker.txt"
```

4. Save the file
5. **Update OBS** — go into your text source properties and browse to the new location

The `r` before the quotes is important — don't delete it.

---

## Troubleshooting

### The tool closes immediately when I double-click it

Something is wrong and the error flashed by too fast to read. Here's how to see it:

1. Open Command Prompt (Windows key → type **cmd** → Enter)
2. Type `cd ` (with a space after it), then drag and drop the folder containing `ticker.py` into the Command Prompt window. Press Enter.
3. Type `python ticker.py` and press Enter
4. Now you'll see the error message. Common fixes below.

### "No module named keyboard"

You need to install the keyboard library. Open Command Prompt and run:

```
pip install keyboard
```

### OBS text isn't updating

- Make sure the text source has **"Read from file"** checked
- Make sure the file path in OBS matches the `OUTPUT_FILE` in the script (default is `C:\obs-ticker.txt`)
- Make sure the script is running (the black terminal window should be open)

### Hotkey doesn't work

- Make sure the terminal window is running (not closed)
- Try running the script **as Administrator**: right-click `ticker.py` → **Run as administrator**
- Make sure another program isn't using the same hotkey

### The quotes look weird after I paste from my phone/Google Docs

Phones and Google Docs use "curly quotes" which break the code. Delete them and retype the quotes using your keyboard in Notepad. Notepad always uses the correct straight quotes.

### I need to change the breaks mid-stream

1. Close the tool (click the terminal window and press Ctrl+C, or just close the window)
2. Edit `ticker.py` in Notepad with your updated breaks
3. Save it
4. Double-click `ticker.py` to restart it

The ticker will reset to the first break in the list.

---

## Using with a Stream Deck (Optional)

If you have an Elgato Stream Deck, you can assign the hotkey to a physical button:

1. Open the Stream Deck app
2. Drag a **Hotkey** action onto a button
3. Click the button in the app, then press **Ctrl+Shift+T**
4. Now that physical button cycles your breaks

You can do the same for the back hotkey on a second button.

---

## Questions?

If something isn't working, open an issue on this GitHub repo and describe what's happening. Include:
- What you see on screen (a screenshot helps)
- What you expected to happen
- Your Windows version
