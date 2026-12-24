#!/bin/bash
# Runs INSIDE the Docker container: rebuild only (reuses existing west workspace).
set -e

# The container image ships a pyelftools which is too old for zephyr main.
# The image's venv is not writable for this user: Install into the workspace.
pip install --upgrade --target "${PWD}/.pydeps" 'pyelftools>=0.32'
export PYTHONPATH="${PWD}/.pydeps"

if [ ! -d .west ]; then
    echo "Error: No existing workspace. Run ./build_and_init.sh first." >&2
    exit 1
fi

echo "--- Building for rpi_pico ---"
west build -b rpi_pico app