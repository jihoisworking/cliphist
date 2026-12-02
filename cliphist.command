#!/bin/bash
# macOS: double-click to open the cliphist_files folder (one text file per day).
# With arguments it runs a command, e.g.:  ./cliphist.command list   ./cliphist.command search github
# Run start.command once first.
cd "$(dirname "$0")" || exit 1

if [ ! -x ".venv/bin/python" ]; then
    echo "Please run start.command first."
    read -n 1 -s -r -p "Press any key to close..."
    exit 1
fi

if [ $# -eq 0 ]; then
    .venv/bin/python cliphist.py view
else
    .venv/bin/python cliphist.py "$@"
fi
