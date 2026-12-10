#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTS Synthesizer using edge-tts.
Generates localized voiceovers synchronized with simulation milestones.
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

# Add script directory to sys.path to import env_resolver
sys.path.insert(0, str(Path(__file__).parent))
import env_resolver


DEFAULT_VOICE = "ja-JP-KeitaNeural"  # Professional male voice, good for documentaries
# Alternatives: "ja-JP-NanamiNeural" (Female), "en-US-ChristopherNeural" (English Doc)


async def synthesize_text(text: str, output_path: str, voice: str = DEFAULT_VOICE, rate: str = "+0%", pitch: str = "+0Hz"):
    """Synthesize a single text chunk to an audio file."""
    import edge_tts

    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    await communicate.save(output_path)


def get_audio_duration_ffprobe(audio_path: str, ffprobe_bin: str) -> float:
    """Get precise duration of an audio file in seconds using ffprobe."""
    import subprocess

    cmd = [
        ffprobe_bin,
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        audio_path,
    ]
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL).strip()
        return float(out)
    except Exception:
        return 0.0


async def process_manifest(manifest_path: str, output_dir: str, voice: str = DEFAULT_VOICE):
    """
    Process a narration manifest JSON:
    [
        {"id": "intro", "timestamp": 0.0, "text": "西暦2050年、地球温暖化は限界を迎えた。"},
        {"id": "milestone_1", "timestamp": 15.0, "text": "100年後の未来、都市は海へと沈んでいく。"}
    ]
    """
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(manifest_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    ffprobe = env_resolver.get_ffprobe_path()
    results = []

    print(f"[*] Processing {len(data)} narration cues using voice: {voice}")

    for idx, item in enumerate(data):
        cue_id = item.get("id", f"cue_{idx:03d}")
        text = item.get("text", "").strip()
        timestamp = float(item.get("timestamp", 0.0))
        cue_voice = item.get("voice", voice)
        rate = item.get("rate", "+0%")

        if not text:
            continue

        filename = f"{cue_id}.mp3"
        dest_file = out_dir / filename

        print(f"  -> [{timestamp:05.1f}s] Generating {filename}: {text[:30]}...")
        await synthesize_text(text, str(dest_file), voice=cue_voice, rate=rate)

        duration = 0.0
        if ffprobe:
            duration = get_audio_duration_ffprobe(str(dest_file), ffprobe)

        results.append({
            "id": cue_id,
            "timestamp": timestamp,
            "duration": round(duration, 3),
            "text": text,
            "file": str(dest_file.resolve()),
        })

    # Save generated manifest summary
    summary_path = out_dir / "narration_result.json"
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"[+] Narration synthesis completed. Result saved to: {summary_path}")
    return results


def main():
    parser = argparse.ArgumentParser(description="Generate narration audio tracks with edge-tts.")
    parser.add_argument("--manifest", required=True, help="Path to narration manifest JSON")
    parser.add_argument("--outdir", default="build/audio/narration", help="Output directory")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="TTS Voice ID")

    args = parser.parse_args()

    asyncio.run(process_manifest(args.manifest, args.outdir, args.voice))


if __name__ == "__main__":
    main()

