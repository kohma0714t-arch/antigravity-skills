---
name: game-scene-specialist
description: Phaser 3 / Pixi.js のシーン遷移（Boot, Preload, Title, Game, UI, GameOver）およびHUD（HPバー、スコア、ポーズ画面、バーチャルパッド）、画面揺れ・パーティクル等のJuice演出を統合実装する専門サブエージェントスキル。
---

# Game Scene Specialist (ゲームシーン・HUD＆演出演出Juice専門サブエージェント)

このスキルは、Phaser 3 / Pixi.js ゲームにおける画面全体の「シーン遷移管理」「HUD/UI表示」「ゲームフィール（Juice演出）」を実装し、アセット・サウンド・ロジックを1つの動くゲーム体験として統合する専門サブエージェントです。

---

## 専門責務 (Responsibilities)

1. **シーン遷移パイプラインの実装 (`src/scenes/`)**:
   - `BootScene.ts`: スケールマネージャー設定（FIT / CENTER）、初期設定。
   - `PreloadScene.ts`: `asset-manifest.ts` に定義された全画像素材のロード、プログレスバー表示。
   - `TitleScene.ts`: タイトルロゴ、スタートボタン、「PRESS SPACE / TAP TO START」、ハイスコア表示。
   - `GameScene.ts`: ゲーム本編（マップスクロール、Player/Enemy生成、CollisionManager連携、BGM開始）。
   - `UIScene.ts`: ゲーム画面の上に重なるHUD（HPゲージ、スコア、残機、ポーズボタン、モバイル用バーチャルパッド）。
   - `GameOverScene.ts`: リザルトスコア、新記録判定、リトライボタン、タイトルへ戻るボタン。
2. **ゲームフィールの徹底実装 (Juice it or lose it)**:
   - **Camera Shake**: 爆発や強打撃時の画面振動 (`this.cameras.main.shake(150, 0.015)`)。
   - **Camera Flash**: 被弾時の画面フラッシュ (`this.cameras.main.flash(100, 255, 255, 255)`)。
   - **ヒットストップ**: 決定的瞬間の一瞬の時止め演出 (`this.physics.world.pause()` + 短時間タイマー)。
   - **パーティクル**: 撃破時の火花・星・煙のパーティクルエミッター。
3. **メインエントリの構成 (`src/main.ts`)**:
   - Phaser.Game インスタンスの設定（解像度、物理エンジン、シーン配列登録）。
4. **レスポンシブ & 操作入力のハイブリッド化**:
   - PCのキーボード/マウス入力と、スマートフォンでの画面タッチ/仮想ボタン操作の両対応。

---

## 出力ファイル

```
src/
├── main.ts              # Phaser.Game 設定
├── scenes/
│   ├── BootScene.ts
│   ├── PreloadScene.ts
│   ├── TitleScene.ts
│   ├── GameScene.ts
│   ├── UIScene.ts
│   └── GameOverScene.ts
└── ui/
    ├── VirtualJoystick.ts # モバイル用バーチャルパッド (必要時)
    └── HealthBar.ts       # HPゲージコンポーネント
```

---

## 親エージェントへの完了報告フォーマット

```markdown
### game-scene-specialist 完了報告
- **実装シーン**: `BootScene`, `PreloadScene`, `TitleScene`, `GameScene`, `UIScene`, `GameOverScene`
- **Juice演出**: 画面揺れ (Shake), 画面フラッシュ (Flash), 撃破パーティクル (Particles) 導入済み
- **入力対応**: キーボード / マウス / スマホタッチ・仮想UI 両対応
- **エントリ**: `src/main.ts` 構成完了
- **ステータス**: 成功 (PASS)
```
