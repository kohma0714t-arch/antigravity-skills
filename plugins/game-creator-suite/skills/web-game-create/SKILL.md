---
name: web-game-create
description: Phaser 3 / Pixi.js / Vite を主軸に、企画・GDD策定から5つの専門サブエージェント（game-asset-specialist, game-audio-specialist, game-logic-specialist, game-scene-specialist, game-qa-specialist）および収益化あり時の条件付きマネタイズ専門エージェント（game-monetization-specialist）を統括・ディスパッチし、自律的に高品質なWebブラウザゲームを制作する親オーケストレータースキル。ユーザーが「/web-game-create」「/game-create」「Webゲームを作りたい」「ブラウザゲームを作りたい」「ゲームを作りたい」「アクションゲームを作りたい」「シューティングゲームを作りたい」「Phaserでゲーム」などに言及した場合は必ずこのスキルを使用すること。
---

# Web Game Creator (マルチサブエージェント・ゲーム制作親オーケストレーター)

このスキルは、**Phaser 3 / Pixi.js** を主軸とし、本格的なWebゲームをゼロから最高品質で構築するための**親オーケストレータースキル**です。

1つのAIにすべてを任せるのではなく、**5つの専門サブエージェント**に開発工程を細分化・委譲し、明確なコンテキスト伝達と最大3回のリトライ修復ループによって、確実に遊べるWebゲームを自律完成させます。

---

## 専門サブエージェント編成と職能

本スキルでは、各専門職の仕様書を内部の `references/` ディレクトリに管理しています。
親エージェントは各サブエージェントをディスパッチする際、対応する `references/<specialist-name>.md` を参照し、その内容および `<SUBAGENT_CONTEXT>` を `invoke_subagent` の `Prompt` に渡して起動します。

| 専門サブエージェント仕様 | 担当フェーズ | 主な職能と成果物 |
| :--- | :--- | :--- |
| **`references/game-monetization-specialist.md`** | マネタイズ戦略＆UX設計（条件付き：Phase 1.5） | 収益化あり／提案希望時のみ起動。Web広告（Poki/CrazyGames/AdSense）・Stripe買い切り/投げ銭・ゲーム内経済を設計した `docs/monetization.md` を策定 |
| **`references/game-asset-specialist.md`** | グラフィック＆ビジュアル | `generate_image` を駆使したキャラクター、エネミー、弾、背景、アイテム、UI素材の自律生成と `asset-manifest.ts` の出力 |
| **`references/game-audio-specialist.md`** | サウンド＆BGM | Web Audio API によるプログラマブル効果音（ジャンプ、射撃、爆発等）およびチプトーンBGM（`sound-manager.ts`）の実装 |
| **`references/game-logic-specialist.md`** | コアループ＆物理・エンティティ | プレイヤー、エネミーAI、弾丸プール、衝突判定、スコアリング、難易度スケジューリング（`entities/*`, `systems/*`）の実装 |
| **`references/game-scene-specialist.md`** | シーン遷移＆HUD・Juice演出 | Boot/Preload/Title/Game/UI/GameOver 各シーン、HPゲージ等のHUD、画面揺れ・パーティクル等Juice演出の統合 |
| **`references/game-qa-specialist.md`** | ビルド検証＆自動修復 | `npm run build`、`tsc --noEmit`、アセットキー整合性検証と、原因別自動修復ディスパッチ（最大3回ループ） |

---

## 実行オーケストレーション・ワークフロー (Sequence)

### Phase 1: 要件ヒアリング & GDD（ゲームデザイン仕様書）策定 [→ Gate 1]
- ユーザーに対話形式でゲームジャンル、操作感、世界観、**マネタイズ方針（なし / あり / 提案希望）と配布先（自社Web / Poki / CrazyGames 等）**を確認。
- **`docs/gdd.md`** に以下を明確に記録：
  - コアループ（Input → Update → Render → Reward）
  - 操作仕様（PCキーボード/マウス + スマホタッチ対応）
  - ゲームオーバー・クリア条件、難易度パラメータ

### Phase 1.5: ゲームマネタイズ専門エージェントのディスパッチ（条件付き）
- Phase 1 で収益化方針が **「あり」または「提案希望」** の場合のみ、Gate 1 前に **`game-monetization-specialist`**（`references/game-monetization-specialist.md`）を起動し、**`docs/monetization.md`** を策定する（コード実装は行わない）。
- プレイ中の強制広告禁止・頻度キャップ・`sound-manager.ts` 一時ミュート連携・抽象ブリッジ仕様を定義し、「マネタイズなし」の場合は本フェーズをスキップする。

### Phase 2: プロジェクト初期化 (Scaffolding)
- Vite + TypeScript を非対話モードでセットアップ：
  ```bash
  npm create vite@latest ./ -- --template vanilla-ts
  npm install phaser
  ```

### Phase 3: 素材・サウンド専門エージェントのディスパッチ (並行/順次) [→ Gate 2]
1. **`game-asset-specialist` を起動**:
   - GDDに基づき、`generate_image` でプレースホルダーなしの実画像を生成。
   - `src/assets/asset-manifest.ts` を出力。
2. **`game-audio-specialist` を起動**:
   - GDDに基づき、Web Audio API による即時再生可能なプログラマブル音源を実装。
   - `src/audio/sound-manager.ts` を出力。

### Phase 4: ロジック・エンティティ専門エージェントのディスパッチ
3. **`game-logic-specialist` を起動**:
   - アセット定義とGDDを渡し、`Player.ts`, `Enemy.ts`, `BulletGroup.ts`, `CollisionManager.ts` を実装。
   - `src/config/constants.ts` にゲームバランス定数を整理。
   - `docs/monetization.md` が存在する場合は同設計書に従い、広告クールダウン・報酬倍率定数およびゲーム内通貨/エンタイトルメント管理ロジックを組み込む。

### Phase 5: シーン・演出・UI統合専門エージェントのディスパッチ [→ Gate 3]
4. **`game-scene-specialist` を起動**:
   - 全素材、サウンド、ロジックを統合し、全シーン（Boot〜GameOver）およびHUDを実装。
   - 画面揺れ（Camera Shake）、フラッシュ、パーティクル等の「Juice演出」を徹底組み込み。
   - `src/main.ts` を構成。
   - `docs/monetization.md` が存在する場合は、リワード復活/報酬2倍導線、抽象広告/決済ブリッジ、`sound-manager.ts` 一時ミュートフックを組み込む。

### Phase 6: QA・自律検証＆自動修復ループ
5. **`game-qa-specialist` を起動**:
   - ビルド（`npm run build`）および型チェック（`tsc --noEmit`）を実行。
   - FAILの場合は原因カテゴリ（ASSET / LOGIC / SCENE / AUDIO）を特定し、該当サブエージェントへ修正指示を再ディスパッチ（最大3回ループ）。
   - PASSするまで自律修復を継続。

### Phase 7: ドキュメント作成 & 完成引き継ぎ [→ Gate 4 (Phase 6 QA結果含む)]
- `README.md` にゲームの遊び方、操作キー、難易度パラメータ（`constants.ts`）の変更方法を記載して完了報告。

---

## 各工程の批判的評価＆ブラッシュアップループ

各ゲート（Gate 1: GDD / Gate 2: アセット＆音響 / Gate 3: ロジック＆シーン/HUD/Juice統合 / Gate 4: QA＆README）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "web-game-create Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で担当サブエージェントへ修正指示を出し、再ビルド・再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

---

## 標準コンテキスト伝達フォーマット (`<SUBAGENT_CONTEXT>`)

各サブエージェント起動時は、以下のMarkdownブロックをプロンプト冒頭に付与してください：

```markdown
<SUBAGENT_CONTEXT>
- **対象ゲーム名**: {ゲームタイトル}
- **参照仕様書**: docs/gdd.md（存在時は docs/monetization.md も参照）
- **担当スペシャリスト**: {サブエージェント名}
- **前提条件・参照成果物**:
  - アセット定義: src/assets/asset-manifest.ts
  - サウンド定義: src/audio/sound-manager.ts
  - ロジック定義: src/entities/ & src/systems/
- **実装対象ファイル**: {ファイル一覧}
- **品質規約**: プレースホルダーの禁止 / Juice演出の徹底 / TypeScript Strict準拠
</SUBAGENT_CONTEXT>
```
