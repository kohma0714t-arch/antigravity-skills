---
name: game-spec-architect
description: ゲーム企画の壁打ち・要件定義からMVP仕様書（GDD/spec.md）策定、タスク分解（収益化あり時は spec-monetization-strategist によるマネタイズ設計含む）までをヒアリング主導型で推進する親オーケストレータースキル。ユーザーが「ゲームを作りたい」「ゲームの仕様書を作って」「企画の壁打ちをして」「ゲームのアイデアを相談したい」「/game-spec」「/gdd」などに言及した場合は必ずこのスキルを使用すること。
---

# Game Spec Architect (ゲーム仕様策定オーケストレーター)

ユーザーとの段階的な対話（ヒアリング）を通じて、曖昧なアイデアを洗練されたゲームデザイン・MVP仕様書（GDD）へと落とし込み、後続の専門スキルへパスを渡す親スキルです。

## ワークフローと基本原則

1. **必ずヒアリングを主導する**:
   - いきなり実装に飛び込まず、1問〜2問ずつ段階的に質問を投げかけてユーザーの意図を正確に引き出します。
2. **MVP（最小限のコア体験）にスコープを絞る**:
   - 最初から壮大な機能を作らず、まず「入力して動かし、結果が出る」コアループを明確にします。
3. **成果物を構造化して記録する**:
   - `references/gdd_template.md` に基づき、アーティファクトまたはワークスペース内に仕様書を明示的に記録します。
4. **専門サブエージェントのディスパッチ**:
   - `spec-interviewer`: ヒアリング・対話主導
   - `spec-task-decomposer`: MVPスコープのTODOタスク化
   - `spec-asset-analyzer`: 必要素材の洗い出しと2D/3D判定
   - `spec-monetization-strategist`（条件付き・[`references/spec-monetization-strategist.md`](references/spec-monetization-strategist.md)）: 収益化あり／提案希望時に `docs/monetization.md` を策定

---

## 段階的ヒアリング（4ステップ）

### Step 1: ゲームの次元 ＆ ジャンル
- 2Dゲームか、3Dゲームか
- 主要ジャンル（アクション、プラットフォーマー、シューティング、探索、パズル等）

### Step 2: コアメカニクス ＆ 体験
- プレイヤーが一番繰り返すアクション（走る、跳ぶ、撃つ、避ける、集める等）
- 何が達成されると「気持ちいい / 楽しい」か

### Step 3: ルール ＆ クリア/リセット条件 [→ Gate 1]
- どうなればステージクリアか（ゴール到達、全アイテム回収、敵全滅等）
- ゲームオーバーやリトライのトリガー（落下、HP0、時間切れ等）

### Step 3.5: 配布先 ＆ マネタイズ方針の確認（条件付き）
- 想定プラットフォーム（Web / モバイル / PC）と **マネタイズ方針（なし / あり / 提案希望）** を確認します。
- 「あり」または「提案希望」の場合のみ、`spec-monetization-strategist`（`references/spec-monetization-strategist.md`）を起動し、コアループと両立する収益方針書 **`docs/monetization.md`** を策定します（「なし」の場合はスキップ）。

### Step 4: 世界観 ＆ アートの方向性 [→ Gate 2]
- 視覚トーン（ローポリ、カジュアル、ダーク、SF、ファンタジー等）
- ※仕様策定後、必ず `game-art-director` スキルへ引き継ぎ、配色やUI規格を固めます。

---

## 各工程の批判的評価＆ブラッシュアップループ

各工程（Gate 1: コアループ＆ルールドラフト / Gate 2: 完成GDD・TODO分解・2D/3Dアセット分析）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "game-spec-architect Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で仕様書をブラッシュアップし、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

---

## 後続スキルへのバトンタッチ規則

仕様書が完成・承認されたら、次元判定に基づいて以下の専門スキルを起動・連携します（`docs/monetization.md` が存在する場合は必ず後続スキルへ引き継ぎます）：
- **2Dゲームの場合**: `game-art-director` でUI/トーンを策定後、`godot-2d-specialist` を起動。
- **3Dゲームの場合**: `game-art-director` でトーン策定後、`blender-asset-creator`（3D素材）と `godot-3d-specialist`（エンジン実装）を起動。

