#!/bin/bash
echo "Checking for updates ..."

HEAD_BEFORE=$(git rev-parse HEAD)

git pull --ff-only

HEAD_AFTER=$(git rev-parse HEAD)

if [ "$HEAD_BEFORE" = "$HEAD_AFTER" ]; then
    echo "Already up to date."
    exit 0
fi

echo "Updating Git Assistor ..."
source .venv/bin/activate 2>/dev/null || source .venv/Scripts/activate
pip install -r requirements.txt
echo "Update complete."