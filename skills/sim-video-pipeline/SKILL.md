---
name: sim-video-pipeline
description: Godot 4.xの確定論的3Dオフスクリーン描画、edge-ttsによるAI音声合成、Python + FFmpegによる多重トラック高画質エンコードを統合し、高品質な縦型3Dシミュレーション動画（時間加速・スケール変化・タイムラプス・カウントダウン等）を自動生成するマルチサブエージェント型親オーケストレータースキル。ユーザーが「シミュレーション動画を作りたい」「時間加速動画を作成して」「Godotで動画を作って」「3Dタイムラプス動画」「スケール比較動画」「/sim-video」「/sim-pipeline」などに言及した場合は必ずこのスキルを使用すること。
---

# Sim Video Pipeline (3Dシミュレーション動画生成親オーケストレーター)

このスキルは、**Godot Engine 4.x**、**edge-tts (AI音声合成)**、**Python**、および **FFmpeg** を主軸とし、高品質な縦型3Dシミュレーション動画（YouTube Shorts / TikTok / Reels向け、1080×1920、60FPS、60秒〜）を自律生成するための**親オーケストレータースキル**です。

1つのAIに全行程を任せるのではなく、開発・制作の各フェーズを専門スタジオのスペシャリストに見立てた **6つの専門サブエージェント** に細分化・委譲し、明確な仕様プロトコル（`<SUBAGENT_CONTEXT>`）と自律検証・自動修復ループによって、放送水準のMP4動画を完成させます。

---

## 専門サブエージェント編成と職能

本スキルでは、各専門職の仕様書を内部の `references/` ディレクトリに管理しています。
親エージェントは各サブエージェントをディスパッチする際、対応する `references/<specialist-name>.md` を参照し、その内容および `<SUBAGENT_CONTEXT>` を `invoke_subagent` の `Prompt` に渡して起動します。

| 専門サブエージェント仕様 | 担当フェーズ | 主な職能と成果物 |
| :--- | :--- | :--- |
| **`references/sim-director-architect.md`** | Phase 1: 企画・タイムライン | テーマヒアリング、時間加速曲線（$\Delta t$ Multiplier）、表示数値の数式モデル、ナレーション原稿とマイルストーンタイムテーブル（`docs/sim_spec.md`）の策定 |
| **`references/sim-godot-scene-specialist.md`** | Phase 2: 3D環境・カメラ | Godot 4.x Forward+ 3D空間、ライティング、PBRマテリアル、縦型9:16画角・シネマティックカメラワーク（`scenes/world.tscn`, `scripts/cinematic_camera.gd`）の実装 |
| **`references/sim-godot-logic-specialist.md`** | Phase 2: 数値ロジック・HUD | 確定論的タイムステップ更新（`scripts/sim_controller.gd`）、絵文字を排除したサイエンス調の美麗な縦型HUD/UI（巨大カウンター・プログレスバー・グラフ）の実装 |
| **`references/sim-audio-specialist.md`** | Phase 2: 音響・TTS合成 | `scripts/tts_synthesizer.py`（edge-tts）によるタイムライン完全同期ナレーション生成、効果音（SE）タイムスタンプ配置、BGMダッキング設計 |
| **`references/sim-godot-render-specialist.md`** | Phase 3: オフスクリーン出力 | Godot 4 の Headless コマ送り確定レンダリング実行（`scripts/capture_runner.py`）、コマ落ちゼロの連番PNG画像（1080×1920 @ 60fps）出力と整合性チェック |
| **`references/sim-video-muxer-specialist.md`** | Phase 4: FFmpeg合成・QA | Python + FFmpeg（`scripts/video_muxer.py`）による連番画像と多重音声の高画質H.264結合、`scripts/qa_validator.py` による自律品質検査（解像度・尺・音ズレ） |

---

## 実行オーケストレーション・ワークフロー (5 Phases)

### Phase 1: 要件定義 & シミュレーション仕様策定 (`sim-director-architect`) [→ Gate 1]
1. ユーザーに対話形式で動画テーマ（例: 人類滅亡カウントダウン、地球温暖化1万年、宇宙の大きさ比較等）、目標尺（基本60秒〜90秒）、ターゲット層を確認。
2. サブエージェント `sim-director-architect` をディスパッチし、**`docs/sim_spec.md`** を作成：
   - 時間加速カーブ（例: $t=0$で1年/秒、後半は指数関数的に $10^{10}$ 年/秒へ加速）
   - HUDに表示する数値指標（年数、温度、スケール、生存率など）の計算式
   - マイルストーン表（秒数ごとのカメラ位置、3D変化、ナレーション、SE）
   - ナレーション原稿（`data/narration_manifest.json`）

### Phase 2: 3Dシーン・ロジック・音響の並行実装 [→ Gate 2]
仕様書 `docs/sim_spec.md` に基づき、3つのサブエージェントをディスパッチします：
1. **`sim-godot-scene-specialist`**:
   - `assets/project.godot.template` を基にプロジェクトを初期化（1080×1920、Forward+）。
   - 3Dノード、ライティング、WorldEnvironment、動的マテリアル、カメラワークを実装。
2. **`sim-godot-logic-specialist`**:
   - `sim_controller.gd`（確定論的固定ステップ計算）を実装。
   - `scenes/hud_overlay.tscn`（巨大カウンター、単位表記、グラフ、洗練されたフォントと半透明グラスモーフィズムカード）を構築。絵文字は完全禁止。
3. **`sim-audio-specialist`**:
   - `python scripts/tts_synthesizer.py --manifest data/narration_manifest.json` を実行し、タイムライン同期音声を生成。
   - `data/se_manifest.json`（各効果音の発生タイミングと音量）を配置。

### Phase 3: 確定論的オフスクリーン・レンダリング (`sim-godot-render-specialist`) [→ Gate 3]
1. **`sim-godot-render-specialist`** をディスパッチ：
   - `python scripts/capture_runner.py --project ./godot_project --output ./build/frames --frames [総フレーム数]` を実行。
   - Godot Headlessにより、GPU負荷に関係なく1フレーム（$1/60$秒）ずつ高精度PNGをレンダリング。
   - レンダリング完了後、`scripts/qa_validator.py --frames-dir ./build/frames` で抜け番や0バイトファイルがないかを自律検証。

### Phase 4: FFmpeg映像・音声合成 & 自律QA (`sim-video-muxer-specialist`) [→ Gate 4]
1. **`sim-video-muxer-specialist`** をディスパッチ：
   - `python scripts/video_muxer.py` を実行し、連番PNG、ナレーション、SE、BGMを1つのMP4にミキシング。
   - エンコード設定: H.264 / CRF 18 / slow / yuv420p / 1080x1920 / 60fps / AAC 320kbps。
   - `python scripts/qa_validator.py --mp4 ./output/simulation_final.mp4` でメタデータ・尺・音声を検査。
   - 不合格（FAIL）の場合は原因特定し、該当サブエージェントへ修正指示を再ディスパッチ（最大3回ループ）。

### Phase 5: 成果物報告 & 引き継ぎ
- 最終生成された動画ファイル（`output/simulation_final.mp4`）のパス、解像度、フレーム数、総尺をユーザーに報告。
- パラメータ調整方法（加速倍率やナレーションの変更方法）を簡潔に案内。

---

## 標準コンテキスト伝達フォーマット (`<SUBAGENT_CONTEXT>`)

各サブエージェント起動時は、以下のMarkdownブロックをプロンプト冒頭に付与してください：

```markdown
<SUBAGENT_CONTEXT>
- **プロジェクト名**: {動画タイトル / テーマ}
- **参照仕様書**: docs/sim_spec.md
- **担当スペシャリスト**: {サブエージェント名}
- **動画フォーマット**: 縦型 9:16 (1080×1920) @ 60 FPS / 目標尺 {目標秒数}秒
- **実行環境**:
  - Godot: C:\Users\t25j423\Desktop\Godot_v4.7.2-stable_win64_console.exe
  - FFmpeg: C:\Users\t25j423\Desktop\edit_video\node_modules\@remotion\compositor-win32-x64-msvc\ffmpeg.exe
  - TTS: edge-tts (Python 3.11)
- **担当リファレンス**: references/{サブエージェント名}.md
- **実装対象 / 成果物**: {ファイルパス一覧}
- **品質規約**: 絵文字禁止 / 確定論的ステップ実行（実時間依存コードの排除） / 完全コマ落ちゼロ
</SUBAGENT_CONTEXT>
```

---

## 自律修復ループ（Self-Healing Loop）

パイプラインの各段階でエラーが発生した場合は、親オーケストレーターが直ちに原因を特定し、専門サブエージェントへ修復を再ディスパッチします：

1. **GDScript構文・パースエラー**:
   - `sim-godot-scene-specialist` または `sim-godot-logic-specialist` にエラーログを渡し、型宣言やAPIの互換性を修正（Godot 4.7.2 準拠）。
2. **フレーム欠落・レンダリング中断**:
   - メモリリークやタイムアウトが原因の場合、`sim-godot-render-specialist` がバッチ分割またはテクスチャ解放処理を追加して再実行。
3. **音ズレ・ナレーション被り**:
   - `sim-audio-specialist` が `narration_result.json` の duration を再計算し、発話速度（`rate: "+10%"` 等）またはタイムスタンプを再調整。

---

## 各工程の批判的評価＆ブラッシュアップループ

各ゲート（Gate 1: `sim_spec.md`＆原稿 / Gate 2: 3Dシーン・HUD・音響 / Gate 3: オフスクリーン連番PNG＆`qa_validator.py` / Gate 4: 最終MP4＆メタデータQA）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "sim-video-pipeline Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で担当サブエージェントへ修正指示を出し、再検証（`qa_validator.py` 含む）の上で再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

