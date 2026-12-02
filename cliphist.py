#!/usr/bin/env python3
"""cliphist - a tiny clipboard history tool.

Usage:
    python cliphist.py watch            # run in the background, records copies
    python cliphist.py view             # open the folder with daily text logs
    python cliphist.py list [-n 20]     # show recent entries
    python cliphist.py search KEYWORD   # find entries containing KEYWORD
    python cliphist.py copy NUMBER      # put entry NUMBER back on the clipboard
    python cliphist.py clear            # delete all history
"""
import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import pyperclip

MAX_ENTRIES = 200
POLL_SECONDS = 0.5
PREVIEW_WIDTH = 70

# History lives in the home folder, not in the repo, so it never gets committed.
HISTORY_FILE = Path(os.environ.get("CLIPHIST_FILE", Path.home() / ".cliphist" / "history.json"))
# Human-readable daily logs (one .txt per day), next to this script.
LOG_DIR = Path(os.environ.get("CLIPHIST_DIR", Path(__file__).resolve().parent / "cliphist_files"))


def load():
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save(entries):
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    HISTORY_FILE.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding="utf-8")


def log_to_file(text):
    """Append the copy to today's text file, e.g. cliphist_files/2026-12-02.txt."""
    now = datetime.now()
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    path = LOG_DIR / f"{now:%Y-%m-%d}.txt"
    text = text.replace("\r\n", "\n")
    # utf-8-sig puts a BOM at the start of a new file so Notepad shows Korean correctly
    with open(path, "a", encoding="utf-8-sig") as f:
        f.write(f"===== {now:%H:%M:%S} =====\n{text}\n\n")


def add(entries, text):
    """Newest first. A repeated text moves to the top instead of duplicating."""
    entries = [e for e in entries if e["text"] != text]
    entries.insert(0, {"text": text, "time": datetime.now().isoformat(timespec="seconds")})
    return entries[:MAX_ENTRIES]


def preview(text):
    one_line = " ".join(text.split())
    if len(one_line) > PREVIEW_WIDTH:
        one_line = one_line[: PREVIEW_WIDTH - 1] + "…"
    return one_line


def show(entries, indexes):
    for i in indexes:
        e = entries[i]
        print(f"{i + 1:>3}  {e['time'][5:16].replace('T', ' ')}  {preview(e['text'])}")


def already_running():
    """Stop a second `watch` from starting (Windows: named mutex, macOS/Linux: file lock)."""
    global _guard  # keep the handle alive for the life of the process
    if os.name == "nt":
        import ctypes

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        _guard = kernel32.CreateMutexW(None, False, "cliphist_watch_mutex")
        return ctypes.get_last_error() == 183  # ERROR_ALREADY_EXISTS
    import fcntl

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    _guard = open(HISTORY_FILE.parent / "watch.lock", "w")
    try:
        fcntl.flock(_guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return True
    return False


def cmd_watch(_args):
    if already_running():
        print("cliphist is already running.")
        return
    print(f"Watching clipboard... (saving to {HISTORY_FILE})  Ctrl+C to stop")
    entries = load()
    last = None
    try:
        while True:
            text = pyperclip.paste()
            if text and text != last:
                last = text
                entries = add(entries, text)
                save(entries)
                log_to_file(text)
                print(f"+ {preview(text)}")
            time.sleep(POLL_SECONDS)
    except KeyboardInterrupt:
        print("\nStopped.")


def cmd_list(args):
    entries = load()
    if not entries:
        print("History is empty. Run `watch` first.")
        return
    show(entries, range(min(args.n, len(entries))))


def cmd_view(args):
    """Open the folder with the daily text logs."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Daily logs are in {LOG_DIR}")
    if args.no_open:
        return
    if os.name == "nt":
        os.startfile(LOG_DIR)
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(LOG_DIR)])
    else:
        subprocess.Popen(["xdg-open", str(LOG_DIR)])


def cmd_search(args):
    entries = load()
    key = args.keyword.lower()
    hits = [i for i, e in enumerate(entries) if key in e["text"].lower()]
    if not hits:
        print("No matches.")
        return
    show(entries, hits)


def cmd_copy(args):
    entries = load()
    if not 1 <= args.number <= len(entries):
        sys.exit(f"No entry #{args.number}. Use `list` to see numbers.")
    pyperclip.copy(entries[args.number - 1]["text"])
    print(f"Copied #{args.number} to the clipboard.")


def cmd_clear(_args):
    save([])
    print("History cleared.")


def main():
    parser = argparse.ArgumentParser(description="Tiny clipboard history tool")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("watch", help="record clipboard changes").set_defaults(func=cmd_watch)

    p = sub.add_parser("list", help="show recent entries")
    p.add_argument("-n", type=int, default=20, help="how many to show (default 20)")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("view", help="open the folder with daily text logs")
    p.add_argument("--no-open", action="store_true", help="only print the folder path, don't open it")
    p.set_defaults(func=cmd_view)

    p = sub.add_parser("search", help="find entries by keyword")
    p.add_argument("keyword")
    p.set_defaults(func=cmd_search)

    p = sub.add_parser("copy", help="copy an entry back to the clipboard")
    p.add_argument("number", type=int)
    p.set_defaults(func=cmd_copy)

    sub.add_parser("clear", help="delete all history").set_defaults(func=cmd_clear)

    args = parser.parse_args()
    if args.cmd is None:  # no command given: show recent history
        args.n = 20
        cmd_list(args)
    else:
        args.func(args)


if __name__ == "__main__":
    main()
