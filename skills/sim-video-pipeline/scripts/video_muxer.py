#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Video Muxer with FFmpeg.
Combines PNG frame sequences, timed narration audio, sound effects (SE), and BGM.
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


def detect_frame_pattern(frames_dir: Path):
    """Detect image sequence filename pattern and starting number."""
    pngs = sorted(list(frames_dir.glob("*.png")))
    if not pngs:
        return None, 0

    first_file = pngs[0].name
    # Match pattern like frame00000000.png or frame_000001.png
    m = re.match(r"^([a-zA-Z_-]*)(\d+)\.png$", first_file)
    if m:
        prefix = m.group(1)
        digits_str = m.group(2)
        digits = len(digits_str)
        start_number = int(digits_str)
        pattern = f"{prefix}%0{digits}d.png"
        return pattern, start_number

    return "frame%08d.png", 0


def mux_simulation_video(
    frames_dir: str,
    output_mp4: str,
    fps: int = 60,
    narration_manifest: str = None,
    bgm_path: str = None,
    bgm_volume: float = 0.25,
    se_manifest: str = None,
):
    """
    Compile video frames and multi-track audio using FFmpeg.
    """
    ffmpeg_bin = env_resolver.get_ffmpeg_path()
    if not ffmpeg_bin:
        print("[!] Error: FFmpeg not found.", file=sys.stderr)
        return False

    out_file = Path(output_mp4).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    frames_path = Path(frames_dir).resolve()
    pattern, start_number = detect_frame_pattern(frames_path)
    if not pattern:
        print(f"[!] Error: No PNG frames found in {frames_path}", file=sys.stderr)
        return False

    input_img_sequence = str(frames_path / pattern)
    print(f"[*] Input frames pattern: {input_img_sequence} (start_number: {start_number}) @ {fps}fps")

    inputs = [
        "-framerate", str(fps),
        "-start_number", str(start_number),
        "-i", input_img_sequence,
    ]
    filter_complex = []
    audio_inputs_count = 0

    # 1. Narration Tracks
    narration_cues = []
    if narration_manifest and Path(narration_manifest).is_file():
        with open(narration_manifest, "r", encoding="utf-8") as f:
            narration_cues = json.load(f)

    for cue in narration_cues:
        fpath = cue.get("file")
        delay_sec = float(cue.get("timestamp", 0.0))
        delay_ms = int(delay_sec * 1000)
        if fpath and Path(fpath).is_file():
            inputs.extend(["-i", str(Path(fpath).resolve())])
            audio_idx = 1 + audio_inputs_count
            audio_inputs_count += 1
            filter_complex.append(f"[{audio_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.0[narr_{audio_idx}];")

    # 2. Sound Effects (SE)
    se_cues = []
    if se_manifest and Path(se_manifest).is_file():
        with open(se_manifest, "r", encoding="utf-8") as f:
            se_cues = json.load(f)

    for se in se_cues:
        fpath = se.get("file")
        delay_sec = float(se.get("timestamp", 0.0))
        vol = float(se.get("volume", 0.8))
        delay_ms = int(delay_sec * 1000)
        if fpath and Path(fpath).is_file():
            inputs.extend(["-i", str(Path(fpath).resolve())])
            audio_idx = 1 + audio_inputs_count
            audio_inputs_count += 1
            filter_complex.append(f"[{audio_idx}:a]adelay={delay_ms}|{delay_ms},volume={vol}[se_{audio_idx}];")

    # 3. BGM Track
    has_bgm = False
    if bgm_path and Path(bgm_path).is_file():
        inputs.extend(["-i", str(Path(bgm_path).resolve())])
        bgm_idx = 1 + audio_inputs_count
        audio_inputs_count += 1
        has_bgm = True
        filter_complex.append(f"[{bgm_idx}:a]volume={bgm_volume}[bgm];")

    # Audio Mixing Filter
    has_audio = audio_inputs_count > 0
    cmd = [ffmpeg_bin, "-y"]
    cmd.extend(inputs)

    if has_audio:
        mix_inputs = []
        for i in range(1, 1 + len(narration_cues)):
            mix_inputs.append(f"[narr_{i}]")
        for i in range(1 + len(narration_cues), 1 + len(narration_cues) + len(se_cues)):
            mix_inputs.append(f"[se_{i}]")
        if has_bgm:
            mix_inputs.append("[bgm]")

        total_audio_streams = len(mix_inputs)
        filter_str = "".join(filter_complex)
        filter_str += f"{''.join(mix_inputs)}amix=inputs={total_audio_streams}:duration=first:dropout_transition=2[aout]"

        cmd.extend([
            "-filter_complex", filter_str,
            "-map", "0:v:0",
            "-map", "[aout]",
            "-c:a", "aac",
            "-b:a", "320k",
            "-ar", "48000",
        ])
    else:
        cmd.extend(["-map", "0:v:0"])

    cmd.extend([
        "-c:v", "libx264",
        "-preset", "slow",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out_file),
    ])

    print(f"[*] Executing FFmpeg command to render: {out_file.name}")
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        print(f"[+] Successfully compiled simulation video: {out_file}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[!] FFmpeg error:\n{e.stderr}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description="Mux video frames and audio using FFmpeg.")
    parser.add_argument("--frames", required=True, help="Directory containing PNG frames")
    parser.add_argument("--output", default="output/simulation_final.mp4", help="Output MP4 path")
    parser.add_argument("--fps", type=int, default=60, help="Framerate")
    parser.add_argument("--narration", help="Path to narration_result.json")
    parser.add_argument("--bgm", help="Path to BGM audio file")
    parser.add_argument("--bgm-vol", type=float, default=0.25, help="BGM volume level (0.0 - 1.0)")
    parser.add_argument("--se", help="Path to se_manifest.json")

    args = parser.parse_args()

    success = mux_simulation_video(
        frames_dir=args.frames,
        output_mp4=args.output,
        fps=args.fps,
        narration_manifest=args.narration,
        bgm_path=args.bgm,
        bgm_volume=args.bgm_vol,
        se_manifest=args.se,
    )
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
