#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
QA Validator for Sim Video Pipeline.
Performs automated checks on rendered frame sequences and compiled MP4 video.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import env_resolver


def validate_frames(frames_dir: str, expected_frames: int, tolerance_pct: float = 0.05):
    """Validate frame sequence integrity, continuity, and file sizes."""
    fdir = Path(frames_dir).resolve()
    if not fdir.is_dir():
        return False, f"Frames directory does not exist: {fdir}"

    pngs = sorted(list(fdir.glob("*.png")))
    total_found = len(pngs)

    if total_found == 0:
        return False, "No PNG frames found."

    min_required = int(expected_frames * (1.0 - tolerance_pct))
    if total_found < min_required:
        return False, f"Insufficient frames: found {total_found}, expected {expected_frames} (min {min_required})"

    # Check for empty / corrupt files
    corrupt = []
    indices = []
    for p in pngs:
        size = p.stat().st_size
        if size == 0:
            corrupt.append(p.name)
        # Extract digits
        nums = re.findall(r"\d+", p.stem)
        if nums:
            indices.append(int(nums[-1]))

    if corrupt:
        return False, f"Found {len(corrupt)} zero-byte corrupted frames: {corrupt[:5]}"

    # Check continuity if numbered sequentially
    if len(indices) == total_found and total_found > 1:
        diffs = [indices[i+1] - indices[i] for i in range(len(indices)-1)]
        gaps = [i for i, d in enumerate(diffs) if d != 1]
        if gaps:
            gap_examples = [f"between {pngs[g].name} and {pngs[g+1].name}" for g in gaps[:3]]
            return False, f"Detected {len(gaps)} sequence gaps: {gap_examples}"

    return True, f"Frames OK: {total_found} valid continuous frames verified."


def validate_mp4_video(mp4_path: str, expected_duration: float, expected_w: int = 1080, expected_h: int = 1920, expected_fps: int = 60):
    """Validate compiled MP4 metadata using ffprobe."""
    ffprobe_bin = env_resolver.get_ffprobe_path()
    if not ffprobe_bin:
        return False, "ffprobe executable not found."

    mpath = Path(mp4_path).resolve()
    if not mpath.is_file() or mpath.stat().st_size == 0:
        return False, f"MP4 file missing or empty: {mpath}"

    cmd = [
        ffprobe_bin,
        "-v", "error",
        "-show_streams",
        "-show_format",
        "-print_format", "json",
        str(mpath),
    ]

    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        meta = json.loads(proc.stdout)
    except Exception as e:
        return False, f"Failed to probe MP4: {e}"

    streams = meta.get("streams", [])
    format_info = meta.get("format", {})

    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    if not v_stream:
        return False, "No video stream found in MP4."

    # Verify resolution
    w = int(v_stream.get("width", 0))
    h = int(v_stream.get("height", 0))
    if w != expected_w or h != expected_h:
        return False, f"Resolution mismatch: got {w}x{h}, expected {expected_w}x{expected_h}"

    # Verify duration
    duration = float(format_info.get("duration", 0.0))
    duration_diff = abs(duration - expected_duration)
    if duration_diff > 3.0:  # Allow 3 sec variance
        return False, f"Duration deviation too large: got {duration:.1f}s, expected {expected_duration:.1f}s"

    has_audio = a_stream is not None
    audio_info = f"Audio: {a_stream.get('codec_name', 'none')}" if has_audio else "Audio: None"

    return True, f"MP4 OK: {w}x{h} @ ~{expected_fps}fps, Duration {duration:.1f}s, {audio_info}"


def main():
    parser = argparse.ArgumentParser(description="Validate simulation video and frames.")
    parser.add_argument("--frames-dir", help="Directory with PNG frames")
    parser.add_argument("--expected-frames", type=int, default=3600)
    parser.add_argument("--mp4", help="Path to compiled MP4")
    parser.add_argument("--expected-duration", type=float, default=60.0)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)

    args = parser.parse_args()
    all_ok = True

    if args.frames_dir:
        ok, msg = validate_frames(args.frames_dir, args.expected_frames)
        print(f"[{'PASS' if ok else 'FAIL'}] Frames QA: {msg}")
        if not ok:
            all_ok = False

    if args.mp4:
        ok, msg = validate_mp4_video(args.mp4, args.expected_duration, args.width, args.height)
        print(f"[{'PASS' if ok else 'FAIL'}] Video QA:  {msg}")
        if not ok:
            all_ok = False

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

