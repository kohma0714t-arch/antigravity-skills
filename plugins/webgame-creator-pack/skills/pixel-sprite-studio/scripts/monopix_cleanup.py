#!/usr/bin/env python3
"""
monopix_cleanup.py - AI生成の偽ピクセルアート修正・真ピクセルグリッド吸着エンジン
Based on handsupmin/mono-pix & aldegad/sprite-gen

AI生成画像に見られる「エッジのぼやけ」「グリッドの不均一」「カラーノイズ」を解消し、
シャープで本格的なドット絵スプライト（PNG透過）へ変換します。
"""

import sys
import os
import argparse
from PIL import Image, ImageOps
from collections import Counter

def is_color_similar(c1, c2, tolerance=30):
    """2つのRGB(A)カラーが類似しているか判定"""
    return sum(abs(a - b) for a, b in zip(c1[:3], c2[:3])) <= tolerance * 3

def remove_background(img, tolerance=35):
    """
    画像の四隅の色を分析し、背景色と判定された領域を透過にする
    """
    img = img.convert("RGBA")
    width, height = img.size
    pixels = img.load()

    # 四隅の色をサンプリング
    corners = [
        pixels[0, 0],
        pixels[width - 1, 0],
        pixels[0, height - 1],
        pixels[width - 1, height - 1]
    ]
    bg_candidates = [c for c in corners if c[3] > 0]
    if not bg_candidates:
        return img  # 既に透明

    bg_color = Counter(bg_candidates).most_common(1)[0][0]

    # フラッドフィルライクに背景を透過化
    for y in range(height):
        for x in range(width):
            c = pixels[x, y]
            if is_color_similar(c, bg_color, tolerance):
                pixels[x, y] = (0, 0, 0, 0)
    return img

def snap_to_pixel_grid(img, target_res=(32, 32), mode_sampling=True):
    """
    画像を真のピクセルグリッドにスナップ。
    mode_sampling=True の場合、各ブロック内の最頻値ピクセルを採用してエッジのぼやけを完全排除。
    """
    img = img.convert("RGBA")
    w, h = img.size
    tw, th = target_res

    # 縮小画像を作成
    small = Image.new("RGBA", (tw, th))
    small_pixels = small.load()

    orig_pixels = img.load()
    bx = w / tw
    by = h / th

    for ty in range(th):
        for tx in range(tw):
            # ブロック内のピクセルを収集
            colors = []
            for sy in range(int(ty * by), int((ty + 1) * by)):
                for sx in range(int(tx * bx), int((tx + 1) * bx)):
                    if sx < w and sy < h:
                        c = orig_pixels[sx, sy]
                        colors.append(c)

            if not colors:
                small_pixels[tx, ty] = (0, 0, 0, 0)
                continue

            # 透明ピクセルの比率をチェック
            opaque_colors = [c for c in colors if c[3] > 128]
            if len(opaque_colors) < len(colors) * 0.4:
                small_pixels[tx, ty] = (0, 0, 0, 0)
            else:
                # 不透明ピクセルの中から最頻値色を選択 (ぼやけ排除)
                most_common = Counter(opaque_colors).most_common(1)[0][0]
                small_pixels[tx, ty] = (most_common[0], most_common[1], most_common[2], 255)

    return small

def quantize_palette(img, max_colors=16):
    """
    カラーパレットを指定色数に量子化（減色）してノイズを除去
    """
    alpha = img.getchannel("A")
    rgb = img.convert("RGB")
    # MEDIANCUTによるパレット量子化
    quantized_rgb = rgb.quantize(colors=max_colors, method=Image.Quantize.MEDIANCUT).convert("RGBA")
    quantized_rgb.putalpha(alpha)
    return quantized_rgb

def remove_isolated_pixels(img):
    """
    周囲4方向に孤立しているゴミピクセル（迷子ドット）を除去
    """
    img = img.copy()
    w, h = img.size
    pixels = img.load()

    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if pixels[x, y][3] > 0:
                neighbors = [
                    pixels[x + 1, y][3],
                    pixels[x - 1, y][3],
                    pixels[x, y + 1][3],
                    pixels[x, y - 1][3]
                ]
                if sum(1 for n in neighbors if n > 0) == 0:
                    pixels[x, y] = (0, 0, 0, 0)
    return img

def process_image(input_path, output_path, target_grid=32, max_colors=16, scale_output=4, remove_bg=True, tolerance=30):
    """
    統合Mono-Pixパイプライン
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    img = Image.open(input_path)

    # Step 1: 背景透過
    if remove_bg:
        img = remove_background(img, tolerance=tolerance)

    # Step 2: ピクセルグリッドスナップ
    snapped = snap_to_pixel_grid(img, target_res=(target_grid, target_grid))

    # Step 3: 孤立ピクセル除去
    cleaned = remove_isolated_pixels(snapped)

    # Step 4: パレット減色量子化
    if max_colors > 0:
        cleaned = quantize_palette(cleaned, max_colors=max_colors)

    # Step 5: プレビュー用またはゲーム用アップスケール（Nearest Neighbor）
    if scale_output > 1:
        out_w = target_grid * scale_output
        out_h = target_grid * scale_output
        final_img = cleaned.resize((out_w, out_h), Image.Resampling.NEAREST)
    else:
        final_img = cleaned

    final_img.save(output_path, "PNG")
    print(f"[Mono-Pix] Successfully cleaned and saved to {output_path} (Grid: {target_grid}x{target_grid}, Colors: {max_colors}, Scale: x{scale_output})")

def main():
    parser = argparse.ArgumentParser(description="Mono-Pix: AIピクセルアート真グリッド補正スクリプト")
    parser.add_argument("input", help="入力画像パス")
    parser.add_argument("output", help="出力PNGパス")
    parser.add_argument("--grid", type=int, default=32, help="対象ピクセル解像度 (16, 24, 32, 48, 64等)")
    parser.add_argument("--colors", type=int, default=16, help="パレット最大色数 (0で無効化)")
    parser.add_argument("--scale", type=int, default=1, help="出力拡大倍率 (ゲームアセット用なら1、視認用なら4や8)")
    parser.add_argument("--no-bg-remove", action="store_true", help="背景自動透過を無効化")
    parser.add_argument("--tolerance", type=int, default=35, help="背景色類似度トレランス")

    args = parser.parse_args()

    process_image(
        input_path=args.input,
        output_path=args.output,
        target_grid=args.grid,
        max_colors=args.colors,
        scale_output=args.scale,
        remove_bg=not args.no_bg_remove,
        tolerance=args.tolerance
    )

if __name__ == "__main__":
    main()

