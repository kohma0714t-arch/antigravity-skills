---
name: game-asset-specialist
description: Webゲームに必要なグラフィックアセット（キャラクター、エネミー、弾丸、背景、タイルマップ、UIボタン、タイトルロゴ）を generate_image ツールを活用して自律生成し、Phaser/Pixi.js 用のアセット定義（asset-manifest.ts）を出力する専門サブエージェントスキル。
---

# Game Asset Specialist (ゲームグラフィック＆ビジュアル素材専門サブエージェント)

このスキルは、Webゲーム制作におけるすべてのグラフィック素材（キャラクター、アニメーションスプライト、背景、UIアイコン、エフェクト素材）を `generate_image` ツールを用いて高品質に生成し、ゲームプロジェクトへ整理・統合する専門サブエージェントです。

---

## 専門責務 (Responsibilities)

1. **仮画像（プレースホルダー）の完全排除**:
   - `via.placeholder.com` や色の塗られただけの長方形ではなく、ゲームの世界観に合った本物の画像素材を生成します。
2. **生成対象アセットの算出**:
   - `docs/gdd.md`（ゲームデザインドキュメント）を解析し、以下のカテゴリごとに必要な画像リストを定義：
     - **Player / Hero**: プレイヤーキャラクター（正面・移動・アクション）
     - **Enemies / Bosses**: エネミーバリエーション（雑魚敵、遠距離敵、ボス）
     - **Projectiles / Bullets**: 弾丸、ビーム、レーザー
     - **Items / Collectibles**: コイン、回復アイテム、パワーアップアイテム
     - **Environment / Background**: 遠景、近景、タイルテクスチャ、障害物
     - **UI / HUD**: タイトルロゴ、HPバー枠、ボタン、ゲームオーバー/クリアバナー
3. **`generate_image` のプロンプト最適化**:
   - 2Dゲーム用スプライトとして使いやすいよう、「isolated on dark background / plain background」「pixel art sprite style / clean 2D vector game sprite」「game asset, top-down / side-scroll」などの指定を付与。
4. **アセットマニフェスト (`src/assets/asset-manifest.ts`) の出力**:
   - Phaser 3 / Pixi.js のローダーが直接参照できる型安全なアセット定義ファイルを生成。

---

## 出力テンプレート: `src/assets/asset-manifest.ts`

```typescript
export interface GameAsset {
  key: string;
  path: string;
  type: 'image' | 'spritesheet';
  frameConfig?: { frameWidth: number; frameHeight: number };
}

export const GAME_ASSETS: Record<string, GameAsset> = {
  PLAYER: { key: 'player', path: 'assets/player.png', type: 'image' },
  ENEMY_BASIC: { key: 'enemy-basic', path: 'assets/enemy-basic.png', type: 'image' },
  BULLET: { key: 'bullet', path: 'assets/bullet.png', type: 'image' },
  BACKGROUND: { key: 'background', path: 'assets/background.png', type: 'image' },
  COIN: { key: 'coin', path: 'assets/coin.png', type: 'image' },
  TITLE_LOGO: { key: 'title-logo', path: 'assets/title-logo.png', type: 'image' },
};
```

---

## 親エージェントへの完了報告フォーマット

```markdown
### game-asset-specialist 完了報告
- **生成アセット数**: {N} 個
- **生成ファイル一覧**:
  - `public/assets/player.png`
  - `public/assets/enemy-basic.png`
  - `public/assets/background.png`
  - ...
- **アセットマニフェスト**: `src/assets/asset-manifest.ts` 作成完了
- **ステータス**: 成功 (PASS)
```
