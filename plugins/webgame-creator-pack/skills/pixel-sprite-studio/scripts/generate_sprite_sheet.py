#!/usr/bin/env python3
"""
generate_sprite_sheet.py - アニメーション連番スプライトシート・アトラス生成スクリプト
Based on aldegad/sprite-gen

複数のスプライトフレーム画像から、正方形/長方形の統合スプライトシート（PNG）と
各種ゲームエンジン対応のJSONマニフェスト（Phaser/Three.js/Godot）を出力します。
"""

import os
import sys
import json
import math
import argparse
from PIL import Image

def pack_spritesheet(input_images, output_png, output_json=None, columns=None, spacing=0):
    if not input_images:
        raise ValueError("No input images provided.")

    images = [Image.open(p).convert("RGBA") for p in input_images]
    frame_names = [os.path.basename(p) for p in input_images]

    # フレームサイズ（最大サイズに統一）
    max_w = max(img.size[0] for img in images)
    max_h = max(img.size[1] for img in images)

    num_frames = len(images)
    if columns is None or columns <= 0:
        # 自動的に正方形に近いカラム数を計算
        columns = math.ceil(math.sqrt(num_frames))
    rows = math.ceil(num_frames / columns)

    sheet_w = columns * max_w + (columns - 1) * spacing
    sheet_h = rows * max_h + (rows - 1) * spacing

    sheet = Image.new("RGBA", (sheet_w, sheet_h), (0, 0, 0, 0))

    frames_manifest = {}

    for idx, (img, name) in enumerate(zip(images, frame_names)):
        col = idx % columns
        row = idx // columns

        x = col * (max_w + spacing)
        y = row * (max_h + spacing)

        # 中央揃えで配置
        offset_x = x + (max_w - img.size[0]) // 2
        offset_y = y + (max_h - img.size[1]) // 2

        sheet.paste(img, (offset_x, offset_y), img)

        frames_manifest[name] = {
            "frame": {"x": x, "y": y, "w": max_w, "h": max_h},
            "rotated": False,
            "trimmed": False,
            "spriteSourceSize": {"x": 0, "y": 0, "w": max_w, "h": max_h},
            "sourceSize": {"w": max_w, "h": max_h}
        }

    sheet.save(output_png, "PNG")
    print(f"[SpriteSheet] Saved sheet to {output_png} ({sheet_w}x{sheet_h}, {columns} cols x {rows} rows, {num_frames} frames)")

    if output_json:
        atlas_data = {
            "frames": frames_manifest,
            "meta": {
                "image": os.path.basename(output_png),
                "format": "RGBA8888",
                "size": {"w": sheet_w, "h": sheet_h},
                "scale": "1"
            }
        }
        with open(output_json, "w", encoding="utf-8") as f:
            json.dump(atlas_data, f, indent=2)
        print(f"[SpriteSheet] Saved atlas manifest to {output_json}")

def main():
    parser = argparse.ArgumentParser(description="スプライトシート・アトラス生成スクリプト")
    parser.add_argument("inputs", nargs="+", help="入力フレーム画像パス（連番画像やワイルドカード展開）")
    parser.add_argument("--out-png", required=True, help="出力スプライトシートPNGパス")
    parser.add_argument("--out-json", help="出力JSONマニフェストパス")
    parser.add_argument("--cols", type=int, default=0, help="1行あたりのフレーム列数 (0で自動計算)")
    parser.add_argument("--spacing", type=int, default=0, help="フレーム間の余白ピクセル")

    args = parser.parse_args()

    pack_spritesheet(
        input_images=args.inputs,
        output_png=args.out_png,
        output_json=args.out_json,
        columns=args.cols,
        spacing=args.spacing
    )

if __name__ == "__main__":
    main()

