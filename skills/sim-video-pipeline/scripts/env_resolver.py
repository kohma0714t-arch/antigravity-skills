#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Environment Resolver Utility for Sim Video Pipeline.
Automatically locates Godot Engine, FFmpeg, and Python environments.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def find_executable(name_candidates, explicit_paths=None):
    """Search for an executable by name in PATH or explicit locations."""
    # 1. Search in system PATH
    for name in name_candidates:
        found = shutil.which(name)
        if found:
            return str(Path(found).resolve())

    # 2. Search in explicit paths
    if explicit_paths:
        for p in explicit_paths:
            path_obj = Path(p)
            if path_obj.is_file() and os.access(path_obj, os.X_OK):
                return str(path_obj.resolve())

    return None


def get_godot_path():
    """Find Godot 4.x executable."""
    user_home = Path.home()
    candidates = ["godot", "godot4", "godot.exe"]
    explicit = [
        user_home / "Desktop" / "Godot_v4.7.2-stable_win64_console.exe",
        user_home / "Desktop" / "Godot_v4.7.2-stable_win64.exe",
        user_home / "Downloads" / "Godot_v4.7.2-stable_win64.exe",
        Path("C:/Program Files/Godot/godot.exe"),
    ]
    return find_executable(candidates, explicit)


def get_ffmpeg_path():
    """Find FFmpeg executable."""
    user_home = Path.home()
    candidates = ["ffmpeg", "ffmpeg.exe"]
    explicit = [
        user_home / "Desktop" / "edit_video" / "node_modules" / "@remotion" / "compositor-win32-x64-msvc" / "ffmpeg.exe",
        user_home / "AppData" / "Local" / "ms-playwright" / "ffmpeg-1011" / "ffmpeg-win64.exe",
        Path("C:/Program Files/FFmpeg/bin/ffmpeg.exe"),
        Path("C:/ffmpeg/bin/ffmpeg.exe"),
    ]
    return find_executable(candidates, explicit)


def get_ffprobe_path():
    """Find FFprobe executable."""
    ffmpeg = get_ffmpeg_path()
    if ffmpeg:
        probe = Path(ffmpeg).parent / ("ffprobe.exe" if sys.platform == "win32" else "ffprobe")
        if probe.is_file():
            return str(probe.resolve())
    candidates = ["ffprobe", "ffprobe.exe"]
    return find_executable(candidates)


def check_environment():
    """Returns a dict with resolved paths and statuses."""
    godot = get_godot_path()
    ffmpeg = get_ffmpeg_path()
    ffprobe = get_ffprobe_path()

    has_edge_tts = False
    try:
        import edge_tts  # noqa: F401
        has_edge_tts = True
    except ImportError:
        pass

    return {
        "godot": godot,
        "ffmpeg": ffmpeg,
        "ffprobe": ffprobe,
        "python": sys.executable,
        "edge_tts_available": has_edge_tts,
    }


if __name__ == "__main__":
    env = check_environment()
    print("=== Sim Video Pipeline Environment Check ===")
    print(f"Godot:    {env['godot'] or 'NOT FOUND'}")
    print(f"FFmpeg:   {env['ffmpeg'] or 'NOT FOUND'}")
    print(f"FFprobe:  {env['ffprobe'] or 'NOT FOUND'}")
    print(f"Python:   {env['python']}")
    print(f"edge-tts: {'OK' if env['edge_tts_available'] else 'MISSING'}")

    if not env["godot"] or not env["ffmpeg"]:
        sys.exit(1)
    sys.exit(0)

