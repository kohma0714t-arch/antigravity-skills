---
name: game-plan-director
description: 24年目のベテランゲームプランナーの設計思考（eremes81）とclaude-gamedev-kitの自律開発・進捗管理ダッシュボードを統合した親ディレクタースキル。企画の壁打ち・コアループ設計・戦闘数値バランス計算（calc_balance.py）・条件付きマネタイズ経済設計（monetization-economist）・Spec→Design→Buildの進行管理を統括する。ユーザーが「ゲームの企画を立てたい」「仕様書を作って」「数値バランスを計算して」「ゲーム開発の進捗を管理して」「/game-plan」「/game-produce」などに言及した場合は必ずこのスキルを使用すること。
---

# Game Plan Director (企画＆進行管理オーケストレーター)

このスキルは、**ベテランゲームプランナーの実務知見（eremes81）**と**自律開発・進行管理フレームワーク（claude-gamedev-kit）**を融合させ、ゲームのアイデア創出から数値バランス設計、タスク進行管理までを統括する親スキルです。

---

## 4大基本原則

1. **ヒアリング主導（段階的対話）**:
   - いきなり実装に飛び込まず、ジャンル、世界観、コアループ、勝利/敗北条件を1〜2問ずつ段階的に確認します。
2. **定量的な数値バランス設計**:
   - 感覚値ではなく、同梱スクリプト `scripts/calc_balance.py` を活用して、レベル別EXP曲線、ステータス推移、TTK（Time To Kill）を計算します。
3. **Spec $\rightarrow$ Design $\rightarrow$ Build サイクル**:
   - 要件定義（Spec）から詳細設計（Design）、実装（Build）、検証（QA）へと体系的に進行します。
4. **進捗ダッシュボードの常時更新**:
   - `docs/game_progress.md` を作成・更新し、現在地とTODOタスクを可視化します。

---

## ワークフロー手順

### Step 1: 要件ヒアリング & コアループ定義 [→ Gate 1]
ユーザーと対話し、以下の項目を整理して `docs/gdd.md`（`references/gdd_template.md` 準拠）に記録します：
- **ジャンル & 次元**: 3D (Three.js) または 2D
- **コアループ**: 「遭遇/行動 $\rightarrow$ 演出フィードバック $\rightarrow$ 報酬 $\rightarrow$ 強化」
- **操作系**: キーボード・マウス、タッチ操作
- **マネタイズ方針（条件付き）**: 「マネタイズなし / あり / 提案希望」および想定配布先（Web / モバイル等）

### Step 2: 数値バランスと成長曲線の算出 [→ Gate 2]
付属の Python スクリプトを実行し、客観的なバランスデータを生成します：
```bash
python <skillDir>/scripts/calc_balance.py --max-level 20 --format markdown --out docs/balance.md
```
- 目標TTK（ザコ敵は2〜4ターン/数秒、ボスは1〜2分）に合致しているか確認・調整します。

### Step 2.5: ゲーム内経済・マネタイズ設計（条件付き：`references/monetization-economist.md`）
- Step 1 で収益化方針が **「あり」または「提案希望」** の場合のみ、`references/monetization-economist.md` に基づいて **`monetization-economist`** を起動し、`docs/balance.md` と矛盾しない通貨・オファー・広告・KPI設計書 **`docs/monetization.md`** を策定します（無課金クリア保証を維持。「マネタイズなし」の場合はスキップ）。

### Step 3: 進捗ダッシュボードの初期化 [→ Gate 3]
`references/dashboard_template.md` を元に `docs/game_progress.md` を作成し、プロジェクトのフェーズとタスク一覧を提示します（`docs/monetization.md` がある場合はマネタイズ導線・抽象フック要件もタスクへ反映）。

### Step 4: 後続専門スキルへのディスパッチ
仕様書が承認されたら、開発内容に応じて専門スキルへ引き継ぎます（`docs/monetization.md` が存在する場合は併せて引き継ぎます）：
- **3D Webゲームの場合**: `threejs-game-director` を起動。
- **2D素材・ドット絵制作の場合**: `pixel-sprite-studio` を起動。

---

## 各工程の批判的評価＆ブラッシュアップループ

各ステップ（Gate 1: GDD / Gate 2: 数値バランス / Gate 3: 進捗ダッシュボード）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "game-plan-director Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で修正し、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

