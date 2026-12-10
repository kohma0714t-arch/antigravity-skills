---
name: threejs-game-director
description: Three.jsウェブゲーム開発の親オーケストレータースキル（majidmanzarpour/threejs-game-skills 準拠）。1行アイデアからの即時3Dプロトタイプ構築（3dviz-pro-max）、ゲームプレイ・グラフィック・UI・音響の専門サブエージェント統括、およびフレーム落ち10大パターンの自動検出・最適化（andrew_game_perf）を一気通貫で実行する。ユーザーが「Three.jsでゲームを作りたい」「3Dブラウザゲームを制作して」「Web 3Dゲームを作って」「/threejs-game」「/3d-webgame」「/three-director」などに言及した場合は必ずこのスキルを使用すること。
---

# Three.js Game Director (3Dウェブゲーム制作オーケストレーター)

このスキルは、**Three.js**、**Vite + TypeScript**、**3D物理エンジン (Cannon-es / Rapier)** を用いて、ブラウザ上で軽快に動作する高品質な3Dゲームを自律制作する親オーケストレータースキルです。

---

## 3大コアフィーチャー

1. **Instant 3D Scaffolder (3dviz-pro-max)**:
   - 「サイバーパンク風の街を飛ぶレースゲーム」「中世のダンジョン探索」などの1行アイデアから、数分でプレイヤーが歩き回れる3Dプロトタイプを立ち上げます。
2. **ディレクター型専門サブエージェント分担 (threejs-game-skills)**:
   - 全てを単一プロンプトで作らず、職能別にサブエージェントをディスパッチします：
     - `Gameplay Systems`: ゲームループ、物理、カメラ追従、ヒットストップ等のゲームフィール
     - `Graphics & Lighting`: PBRマテリアル、影、ポストプロセス演出
     - `UI & HUD`: 操作オーバーレイ、HPバー、スコア
     - `Audio Systems`: Web Audio API / PositionalAudio による立体音響
3. **フレーム落ち・メモリリーク自動修復 (andrew_game_perf)**:
   - `references/performance-patterns.md` に基づき、ループ内Vector3アロケーション排除、InstancedMeshによるドローコール集約、`dispose()` による確実なリソース破棄を徹底します。

---

## 開発ワークフロー

### Step 1: 要件確認 & スキャフォールディング
- 視点（TPS / FPS / 見下ろし）およびコアループを確認。
- プロジェクト未作成の場合は Vite + TypeScript 環境を即時初期化：
  ```bash
  npm create vite@latest ./ -- --template vanilla-ts
  npm install three cannon-es
  npm install -D @types/three
  ```

### Step 2: 即時プレイアブルプロトタイプの生成 [→ Gate 1]
- `src/main.ts` に最小構成の三人称コントローラー、プレースホルダー地形、障害物、ライティングを即座に構築し、動作確認可能な状態にします。

### Step 3: ゲームプレイシステム & フィールの組み込み [→ Gate 2]
- `references/gameplay-systems.md` に基づき、ヒットストップ、カメラ揺れ、滑らかな補間（Lerp）、敵AIを実装。

### Step 4: パフォーマンス最適化・QAレビュー [→ Gate 3]
- `references/performance-patterns.md` のチェックリストを適用：
  - `pixelRatio` が 2 にクランプされているか？
  - メッシュやパーティクルの大量生成に `InstancedMesh` が使われているか？
  - オブジェクト破棄時に `geometry.dispose()` / `material.dispose()` が呼ばれているか？
- ビルドコマンド `npm run build` でTypeScript型エラーがないか自律検証。

---

## 各工程の批判的評価＆ブラッシュアップループ

各工程（Gate 1: 初期プロトタイプ / Gate 2: ゲームプレイ・グラフィック・UI・音響統合 / Gate 3: 最適化＆ビルドQA）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "threejs-game-director Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で修正し、再ビルド・再検証の上で再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

