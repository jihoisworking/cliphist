#!/bin/bash
# macOS: stops the background recorder started by start.command.
if pkill -f "cliphist.py watch"; then
    echo "cliphist stopped."
else
    echo "cliphist was not running."
fi
sleep 2
