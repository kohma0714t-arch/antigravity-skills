#!/usr/bin/env bash
# Antigravity Skills Installer for macOS / Linux
set -e

TARGET="${1:-global}" # "global" (~/.gemini/config/skills) or "workspace" (./.agents/skills)

echo "=========================================="
echo " Antigravity Skills Ecosystem Installer   "
echo "=========================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$SCRIPT_DIR/skills"

if [ "$TARGET" = "workspace" ]; then
    DEST_DIR="$(pwd)/.agents/skills"
else
    DEST_DIR="$HOME/.gemini/config/skills"
fi

echo "Installing skills to: $DEST_DIR"
mkdir -p "$DEST_DIR"

if [ -d "$SKILLS_SRC" ]; then
    cp -R "$SKILLS_SRC"/* "$DEST_DIR/"
else
    echo "Downloading latest skills from GitHub..."
    TEMP_DIR=$(mktemp -d)
    curl -sL "https://github.com/kohma0714t-arch/antigravity-skills/archive/refs/heads/main.tar.gz" | tar -xz -C "$TEMP_DIR"
    cp -R "$TEMP_DIR/antigravity-skills-main/skills"/* "$DEST_DIR/"
    rm -rf "$TEMP_DIR"
fi

echo ""
echo "Successfully installed all Antigravity skills!"
ls -la "$DEST_DIR"
