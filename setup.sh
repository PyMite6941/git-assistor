#!/bin/bash
echo "Setting up Git Assistor ..."
python -m venv .venv
source .venv/bin/activate 2>/dev/null || source .venv/Scripts/activate
pip install -r requirements.txt
echo "Setup complete. Run ./run.sh to start."