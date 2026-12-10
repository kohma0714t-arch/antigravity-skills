---
name: godot-3d-specialist
description: Godot 4.xでの3Dゲーム（3Dアクション、TPS、探索、アリーナ等）の開発を専門に行う親オーケストレータースキル。CharacterBody3D、三人称追従カメラ（SpringArm3D）、3D物理、Blender（.blend）直接統合、WorldEnvironment・ライティング、3D VFX・音響、絵文字を排除した洗練されたUI、およびCLI自動検証を統括する。ユーザーが「Godotで3Dゲームを作りたい」「3Dアクションを実装して」「BlenderモデルをGodotの3D空間に配置して」「/godot-3d」などに言及した場合は必ずこのスキルを使用すること。
---

# Godot 3D Specialist (Godot 3D専門開発オーケストレーター)

Godot 4.x（Forward Plus / D3D12 / GDScript）における3Dゲーム開発を専門に担当し、物理、ステートマシン、Blenderアセット統合、レベル構築、3D VFX・音響、CLI自動検証までを自律的に推進するスキルです。

## ワークフロー

1. **仕様 ＆ デザイン受領 [→ Gate 1]**:
   - `game-spec-architect` の仕様書および `game-art-director` のデザイン規約（絵文字禁止、3〜5色パレット、トーンマッピング指針）を受け取ります。
2. **サブエージェント分業による実装 [→ Gate 2]**:
   - `3d-logic-specialist`: `CharacterBody3D`、三人称追従カメラ（`Camera3D` + `SpringArm3D`）、ステートマシン（`references/3d_state_machine.gd`）。
   - `3d-level-specialist`: Blenderの `.blend` ファイル（`-col` 自動コリジョン付）のシーンインスタンス化、足場、ライティング（`DirectionalLight3D` + 影）。
   - `3d-ui-specialist`: 3D空間と親和性の高いモダンなHUD、クリア・リザルト演出。
   - `3d-vfx-audio-specialist`: `GPUParticles3D`（衝撃波、煙、光）、3D位置指定オーディオ（`references/3d_audio_vfx_manager.gd`）。
3. **自律検証（QA） [→ Gate 3]**:
   - `Godot_v4.7.2-stable_win64_console.exe --headless --quit` を実行。
   - インポート漏れやパースエラーを自動検知・即座に自己修復（Exit code 0 保証）。
4. **ユーザー節目確認**:
   - 各フェーズの節目で実機確認手順（F5）を報告し、ユーザーのフィードバックと承認を得て次のステップに進みます。

---

## 各工程の批判的評価＆ブラッシュアップループ

各ゲート（Gate 1: 3Dシーン設計 / Gate 2: 3D実装 / Gate 3: CLI自律検証＆最終QA）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "godot-3d-specialist Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で担当サブエージェントへ修正指示を出し、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

