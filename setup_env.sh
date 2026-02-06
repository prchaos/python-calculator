#!/bin/zsh

# 1. Create the env if it doesn't exist
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "Environment created."
fi

# 2. Activate it
source .venv/bin/activate
echo "Environment activated!"

# 3. Install dependencies
pip install -r requirements.txt