#!/bin/bash
# Runs INSIDE the Docker container: full west init + update + build.
set -e

# The container image ships a pyelftools which is too old for zephyr main.
# The image's venv is not writable for this user: Install into the workspace.
pip install --upgrade --target "${PWD}/.pydeps" 'pyelftools>=0.32'
export PYTHONPATH="${PWD}/.pydeps"

rm -rf .west bootloader build dts modules tools zephyr

echo "--- Initialising west workspace ---"
west init -l app
west update --narrow --fetch-opt=--depth=1

echo "--- Building for rpi_pico ---"
west build -b rpi_pico app