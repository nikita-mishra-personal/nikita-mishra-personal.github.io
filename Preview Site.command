#!/bin/bash
# Double-click in Finder to open the site at http://localhost:4000 (close the window to stop).
cd "$(dirname "$0")"
exec python3 scripts/preview.py
