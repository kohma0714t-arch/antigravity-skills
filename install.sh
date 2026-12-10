#!/usr/bin/env bash
# Antigravity Skills & Plugins Installer for macOS / Linux
set -e

TARGET="${1:-global}"              # "global" (~/.gemini/config) or "workspace" (./.agents/skills)
BRANCH="${2:-skills_new_2026_12}"  # branch name for remote download

echo "=========================================="
echo " Antigravity Skills Ecosystem Installer   "
echo "=========================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_SKILLS_SRC="$SCRIPT_DIR/skills"
REPO_PLUGINS_SRC="$SCRIPT_DIR/plugins"

if [ "$TARGET" = "workspace" ]; then
    DEST_SKILLS_DIR="$(pwd)/.agents/skills"
    DEST_PLUGINS_DIR=""
else
    DEST_SKILLS_DIR="$HOME/.gemini/config/skills"
    DEST_PLUGINS_DIR="$HOME/.gemini/config/plugins"
fi

copy_clean_dir() {
    local src="$1"
    local dst="$2"
    [ -d "$src" ] || return 0
    mkdir -p "$dst"
    if command -v rsync >/dev/null 2>&1; then
        rsync -a --exclude='__pycache__/' --exclude='*.pyc' --exclude='.git/' --exclude='.env*' "$src"/ "$dst"/
    else
        cp -R "$src"/* "$dst"/
        find "$dst" -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
        find "$dst" -type f -name '*.pyc' -delete 2>/dev/null || true
    fi
}

TEMP_DIR=""
cleanup() {
    if [ -n "$TEMP_DIR" ] && [ -d "$TEMP_DIR" ]; then
        rm -rf "$TEMP_DIR"
    fi
}
trap cleanup EXIT

if [ -d "$REPO_SKILLS_SRC" ]; then
    echo "Installing from local repository..."
    SRC_SKILLS="$REPO_SKILLS_SRC"
    SRC_PLUGINS="$REPO_PLUGINS_SRC"
else
    echo "Downloading latest skills from GitHub (branch: $BRANCH)..."
    TEMP_DIR=$(mktemp -d)
    curl -fsSL "https://github.com/kohma0714t-arch/antigravity-skills/archive/refs/heads/${BRANCH}.tar.gz" | tar -xz -C "$TEMP_DIR"
    EXTRACTED_ROOT=$(find "$TEMP_DIR" -mindepth 1 -maxdepth 1 -type d | head -n 1)
    SRC_SKILLS="$EXTRACTED_ROOT/skills"
    SRC_PLUGINS="$EXTRACTED_ROOT/plugins"
fi

echo "Installing skills to: $DEST_SKILLS_DIR"
copy_clean_dir "$SRC_SKILLS" "$DEST_SKILLS_DIR"

if [ -n "$DEST_PLUGINS_DIR" ] && [ -d "$SRC_PLUGINS" ]; then
    echo "Installing plugins to: $DEST_PLUGINS_DIR"
    copy_clean_dir "$SRC_PLUGINS" "$DEST_PLUGINS_DIR"
    echo ""
    echo "[Notice] Enable plugins via /plugin or in ~/.gemini/config/config.json:"
    echo '  "app-dev-suite", "game-creator-suite", "webgame-creator-pack"'
fi

echo ""
echo "Successfully installed Antigravity skills!"
ls -la "$DEST_SKILLS_DIR"
