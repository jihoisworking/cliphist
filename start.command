#!/bin/bash
# macOS: double-click to start recording the clipboard in the background.
# First run sets everything up automatically (needs Python 3).
cd "$(dirname "$0")" || exit 1

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 was not found."
    echo "Install it from https://www.python.org/downloads/ and run this again."
    read -n 1 -s -r -p "Press any key to close..."
    exit 1
fi

if [ ! -x ".venv/bin/python" ]; then
    echo "Setting up for the first time..."
    python3 -m venv .venv || exit 1
fi
.venv/bin/python -m pip install -q -r requirements.txt

nohup .venv/bin/python cliphist.py watch >/dev/null 2>&1 &
disown
echo "cliphist is running in the background."
echo "You can close this window. Run stop.command to stop it."
sleep 3
