#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Godot Headless Capture Runner.
Launches Godot Engine in headless deterministic mode and monitors frame output.
"""

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import env_resolver


def run_godot_capture(project_dir: str, output_frames_dir: str, total_frames: int, timeout_sec: int = 600, extra_args=None):
    """
    Launch Godot 4.x headless to render deterministic frames.
    """
    godot_bin = env_resolver.get_godot_path()
    if not godot_bin:
        print("[!] Error: Godot 4.x executable not found.", file=sys.stderr)
        return False

    proj_path = Path(project_dir).resolve()
    frames_path = Path(output_frames_dir).resolve()
    frames_path.mkdir(parents=True, exist_ok=True)

    print(f"[*] Starting Godot Headless Render:")
    print(f"    Binary:      {godot_bin}")
    print(f"    Project:     {proj_path}")
    print(f"    Frames Dir:  {frames_path}")
    print(f"    Target:      {total_frames} frames")

    # Command arguments for Godot 4
    cmd = [
        godot_bin,
        "--headless",
        "--path", str(proj_path),
    ]
    if extra_args:
        cmd.extend(extra_args)

    start_time = time.time()
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")

    print("[*] Monitoring frame generation progress...")
    last_count = 0

    try:
        while proc.poll() is None:
            # Count current generated png files
            png_files = list(frames_path.glob("*.png"))
            current_count = len(png_files)

            if current_count != last_count:
                last_count = current_count
                pct = (current_count / total_frames * 100.0) if total_frames > 0 else 0
                elapsed = time.time() - start_time
                fps_render = (current_count / elapsed) if elapsed > 0 else 0
                print(f"    Progress: {current_count}/{total_frames} frames ({pct:5.1f}%) | Speed: {fps_render:5.1f} fps", end="\r")

            if total_frames > 0 and current_count >= total_frames:
                print(f"\n[+] Target {total_frames} frames reached! Stopping process...")
                proc.terminate()
                break

            if time.time() - start_time > timeout_sec:
                print(f"\n[!] Timeout reached ({timeout_sec}s). Terminating Godot...")
                proc.kill()
                return False

            time.sleep(0.5)

        proc.wait(timeout=10)
    except KeyboardInterrupt:
        print("\n[!] User interrupted. Stopping Godot...")
        proc.kill()
        return False
    except Exception as e:
        print(f"\n[!] Process error: {e}")
        proc.kill()
        return False

    final_pngs = list(frames_path.glob("*.png"))
    elapsed_total = time.time() - start_time
    print(f"\n[+] Render completed in {elapsed_total:.1f}s. Generated {len(final_pngs)} frames.")
    return len(final_pngs) >= (total_frames * 0.95)  # Allow slight margin or exact match


def main():
    parser = argparse.ArgumentParser(description="Run Godot headless frame capture.")
    parser.add_argument("--project", default="./godot_project", help="Godot project path")
    parser.add_argument("--output", default="./build/frames", help="Frames output directory")
    parser.add_argument("--frames", type=int, default=3600, help="Target total frames (60s @ 60fps = 3600)")
    parser.add_argument("--timeout", type=int, default=1200, help="Timeout in seconds")

    args = parser.parse_args()
    success = run_godot_capture(args.project, args.output, args.frames, args.timeout)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

