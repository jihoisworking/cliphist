# cliphist

A tiny clipboard history tool for Windows and macOS. It quietly records everything you copy, saves it as one text file per day, and lets you search it or copy an old entry back.

Lost something you copied a minute ago? Open today's file and it's there.

## Download

Pick the file for your computer:

- **Windows:** [cliphist-windows.zip](https://github.com/jihoisworking/cliphist/releases/latest/download/cliphist-windows.zip)
- **macOS:** [cliphist-macos.zip](https://github.com/jihoisworking/cliphist/releases/latest/download/cliphist-macos.zip)

Then follow the quick start for your system below. All versions are on the [Releases page](https://github.com/jihoisworking/cliphist/releases).

## Features

- Records text you copy, in the background, with no window.
- One readable text file per day (`cliphist_files/2026-12-02.txt`).
- Search the history and put an old entry back on the clipboard.
- Double-click setup. No manual `pip install` needed.

## Quick start (Windows)

1. Install [Python 3.8+](https://www.python.org/downloads/). During setup, check **"Add python.exe to PATH"**.
2. Download **cliphist-windows.zip** (see [Download](#download)) and unzip it.
3. Double-click **`start.bat`**.
   The first run sets itself up (it takes a few seconds). The window then closes by itself and recording continues in the background.
4. Copy things as usual.
5. Double-click **`cliphist.bat`** to open the `cliphist_files` folder, then open a day's file in Notepad. Press `Ctrl+F` to search and copy what you need.
6. Double-click **`stop.bat`** to stop recording.

Restarting your PC also stops it. Run `start.bat` again after a reboot.

## Quick start (macOS)

> macOS support is new and has **not been tested on a real Mac yet**. Please open an issue if something breaks.

1. Make sure Python 3 is installed. Open Terminal and run `python3 --version`. If it is missing, macOS offers to install the developer tools, or you can get Python from [python.org](https://www.python.org/downloads/).
2. Download **cliphist-macos.zip** (see [Download](#download)) and unzip it.
3. Double-click **`start.command`**. It sets itself up on the first run, starts recording in the background, and you can close the window.
   - If macOS says it can't verify the file, right-click `start.command`, choose **Open**, then **Open** again. You only need to do this once per file.
   - If double-clicking does nothing, run `chmod +x *.command` once in Terminal inside the unzipped folder.
4. Double-click **`cliphist.command`** to open the `cliphist_files` folder with the daily text files.
5. Double-click **`stop.command`** to stop recording.

Restarting your Mac also stops it. Run `start.command` again after a reboot. The terminal commands below work on a Mac as `./cliphist.command list`, `./cliphist.command search github`, and so on.

## What the daily files look like

```
===== 09:27:41 =====
https://github.com/

===== 09:31:05 =====
meeting notes for Friday
- send the report
- book the room
```

Each copy gets a time stamp, then the text exactly as you copied it, including line breaks. Newer copies are added at the bottom.

## Terminal commands

Open a terminal in this folder. In PowerShell, put `.\` in front (for example `.\cliphist list`). On a Mac, use `./cliphist.command` instead of `cliphist`.

| Command | What it does |
|---|---|
| `cliphist` | Opens the `cliphist_files` folder (same as double-clicking `cliphist.bat`) |
| `cliphist list` | Shows the 20 most recent entries as one-line previews |
| `cliphist list -n 50` | Shows the 50 most recent entries |
| `cliphist search github` | Shows entries that contain "github" |
| `cliphist copy 3` | Puts entry #3 from `list` back on the clipboard |
| `cliphist clear` | Deletes the history (the daily files stay, see below) |

Example:

```
> cliphist list
  1  12-02 14:31  https://github.com/
  2  12-02 14:29  def add(entries, text):
  3  12-02 14:20  meeting notes for Friday

> cliphist copy 3
Copied #3 to the clipboard.
```

### Without the helper scripts (any system)

```
pip install -r requirements.txt
python cliphist.py watch      # run in a terminal and leave it open
python cliphist.py list
```

On Linux you may need `xclip` or `xsel` installed for the clipboard to work. The helper scripts for background start and stop cover Windows and macOS only.

## Where things are stored

| What | Where |
|---|---|
| Daily text files | `cliphist_files/` next to the program (set `CLIPHIST_DIR` to move it) |
| History used by `list`, `search`, `copy` | `~/.cliphist/history.json` (set `CLIPHIST_FILE` to move it) |

- The history keeps the latest 200 entries. Copying the same text again moves it to the top instead of duplicating it.
- The daily files are **not** deleted automatically. Delete old ones yourself when you no longer need them.
- `cliphist_files/` is in `.gitignore`, so it is never committed if you fork this repo.
- Editing a daily file does not change the history.

## Privacy

Everything you copy is saved as **plain text**, including passwords and personal data. Nothing is sent over the network, but anyone who can open your files can read it.

- Run `stop.bat` before copying secrets.
- Delete the matching file in `cliphist_files/` afterwards, and run `cliphist clear` to wipe the history.

## Troubleshooting

- **"Python was not found"**: install Python and check "Add python.exe to PATH", then run `start.bat` again.
- **Nothing is being recorded**: run `stop.bat`, then `start.bat`.
- **Only text is recorded**: images and files you copy are ignored.

## License

[MIT](LICENSE)

---

Made by [jihoisworking](https://github.com/jihoisworking) · crib #1
