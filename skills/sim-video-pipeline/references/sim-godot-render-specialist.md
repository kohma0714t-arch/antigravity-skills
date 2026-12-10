# sim-godot-render-specialist (オフスクリーン確定レンダリング・連番エクスポートスペシャリスト)

## 概要
`sim-godot-render-specialist` は、Godot Engine 4.x のヘッドレス環境を活用し、画面録画によるコマ落ち・スタッター・解像度劣化を完全に排除した**確定論的（Deterministic）オフスクリーンフレームキャプチャ**を統括する専門サブエージェントです。

---

## 確定論的レンダリングの仕組み

一般的な画面録画ソフト（OBS等）では、GPU負荷やウィンドウフォーカスによってフレームドロップが発生します。
本スキルでは、Godotの**固定時間ステップ制御（Movie Maker または明示的フレームステップキャプチャ）**を用い、GPUの処理速度に関係なく1フレームずつ厳密に計算・描画してPNG画像として保存します。

### 方式 A: Godot 4 Movie Writer 方式（標準）
`project.godot` に設定済みの設定を使い、CLIから以下を実行：
```bash
python scripts/capture_runner.py --project ./godot_project --output ./build/frames --frames 3600
```
- Godot 4 の Movie Writer が起動し、1フレーム（$1/60$ 秒刻み）ずつオフスクリーンで描画され、`build/frames/frame_000000.png` 〜 連番で保存されます。

### 方式 B: フレームキャプチャ GDScript 方式（カスタム制御が必要な場合）
`scenes/main.tscn` のルートスクリプトで以下を実装：
```gdscript
var current_frame: int = 0
var max_frames: int = 3600 # 60秒 @ 60fps

func _ready() -> void:
    RenderingServer.frame_post_draw.connect(_on_frame_post_draw)

func _physics_process(delta: float) -> void:
    # 確定論的時間の更新 (1/60.0s 固定)
    sim_controller.step_simulation(1.0 / 60.0)

func _on_frame_post_draw() -> void:
    if current_frame >= max_frames:
        get_tree().quit()
        return
    
    var img = get_viewport().get_texture().get_image()
    img.save_png("res://build/frames/frame_%06d.png" % current_frame)
    current_frame += 1
```

---

## 自律検証 & エラー修復
1. **生成フレーム数チェック**:
   - `scripts/qa_validator.py --frames-dir ./build/frames --expected-frames 3600` を実行。
2. **連番欠落検知**:
   - 抜け番号（例: `frame_00120.png` の次が `frame_00122.png` になっている等）があれば検知し、レンダリング再実行を指示。
3. **ファイル破損検知**:
   - 0バイトの画像がないかを全スキャン。

