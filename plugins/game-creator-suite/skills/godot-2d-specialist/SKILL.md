---
name: godot-2d-specialist
description: Godot 4.xでの2Dゲーム（プラットフォーマー、トップダウン、パズル等）の開発を専門に行う親オーケストレータースキル。CharacterBody2D物理、ステートマシン、TileMapLayer、VFX、オーディオ管理、絵文字を排除した洗練されたUI、およびCLI自動検証を統括する。ユーザーが「Godotで2Dゲームを作りたい」「2Dゲームを実装して」「2Dの当たり判定や物理を設定して」「/godot-2d」などに言及した場合は必ずこのスキルを使用すること。また、素材やステージの制作が必要な場合は、game-2d-asset-crafter、topdown-2d-map-architect、character-2d-animatorと自動連携して開発を進めること。
---

# Godot 2D Specialist (Godot 2D専門開発オーケストレーター)

Godot 4.x（GDScript）における2Dゲーム開発を専門に担当し、物理、ステートマシン、レベルデザイン、UI、CLI自動検証までを自律的に推進するスキルです。

---

## 統合パイプライン連携フロー

```mermaid
flowchart TD
    Art["game-art-director<br>(デザイン規約策定)"] --> Asset["game-2d-asset-crafter<br>(素材切り出し・品質テスト)"]
    Asset --> Map["topdown-2d-map-architect<br>(TileMapLayerステージ生成)"]
    Asset --> Anim["character-2d-animator<br>(SpriteFramesアニメーション生成)"]
    
    Map -- "stage_*.tscn" --> Godot["godot-2d-specialist<br>(シーン統合・物理・カメラ・HUD・CLI検証)"]
    Anim -- "player_frames.tres" --> Godot
    
    Godot --> Game["プレイアブル2Dゲーム完成 (F5実行)"]
```

---

## ワークフロー

### 1. 仕様 ＆ アート受領（または上流スキル連携） [→ Gate 1]
- `game-spec-architect` の仕様書と `game-art-director` のデザイン規約（絵文字禁止、指定カラーパレット）をインプットにします。
- **素材・ステージが未作成の場合**:
  - `game-2d-asset-crafter` を呼び出してデザイン画像から素材・スプライトを抽出。
  - `topdown-2d-map-architect` を呼び出して `TileMapLayer` ステージシーン（`.tscn`）を生成。
  - `character-2d-animator` を呼び出して 4方向 `SpriteFrames`（`.tres`）を生成。

### 2. サブエージェント分業による実装 [→ Gate 2]
- **`2d-logic-specialist`**:
  - `CharacterBody2D` に `character-2d-animator` の `SpriteFrames` をアタッチ。
  - ステートマシン（`references/2d_state_machine.gd`）と4方向入力（Idle, Walk, Dash, Attack, Hurt, Death）を実装。
- **`2d-level-specialist`**:
  - `topdown-2d-map-architect` で生成された `TileMapLayer` ステージシーンをメインシーンに読み込み。
  - プレイヤーのスポーン位置設定、カメラ追従（`Camera2D` スムージング）を構成。
- **`2d-ui-specialist`**:
  - 絵文字を排除した洗練されたテクスチャHUD（ライフバー、スコア、ミニマップ）。
- **`2d-vfx-audio-specialist`**:
  - `CPUParticles2D`（土煙、剣撃火花、ヒットストップ）、オーディオ管理（`references/2d_audio_vfx_manager.gd`）。
  - 実装統合後、**Gate 2** の批判的評価を通過させます。

### 3. 自律検証（QA） [→ Gate 3]
- `Godot_v4.7.2-stable_win64_console.exe --headless --quit` でパースエラー・読込エラー・未バインドシグナルを検出。
- エラーがあれば即座に自己修復を行い、Exit code 0 を担保した上で Gate 3 評価を通過させます。

### 4. ユーザー節目確認
- 各フェーズの節目で実装内容と起動手順（F5実行）を報告し、ユーザーの承認を得ます。

---

## 各工程の批判的評価＆ブラッシュアップループ

各ゲート（Gate 1: 統合設計 / Gate 2: サブエージェント実装 / Gate 3: CLI自律検証＆最終QA）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "godot-2d-specialist Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で担当サブエージェントへ修正指示を出し、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。
