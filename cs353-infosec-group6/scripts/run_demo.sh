#!/usr/bin/env bash
# Start the CS353 Group 6 local assessment dashboard (own lab network only).
set -e
cd "$(dirname "$0")/.."
echo "Starting dashboard backend on http://127.0.0.1:${PORT:-8000}"
echo "Open that address in your browser. Press Ctrl+C to stop."
python3 src/server.py
