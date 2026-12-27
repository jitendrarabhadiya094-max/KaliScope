#!/bin/bash

PROJECT_DIR="/home/kali/NetShield"
cd "$PROJECT_DIR" || exit 1

if ss -ltn | grep -q ':5000'; then
    xdg-open http://127.0.0.1:5000
    exit 0
fi

"$PROJECT_DIR/venv/bin/python" "$PROJECT_DIR/scanner/app.py" &
SERVER_PID=$!

sleep 3

if kill -0 "$SERVER_PID" 2>/dev/null; then
    xdg-open http://127.0.0.1:5000
else
    echo "KaliScope server failed to start."
    read -r -p "Press Enter to close..."
fi
