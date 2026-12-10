# Phaser 3 + TypeScript + Vite ゲーム実装リファレンス

Phaser 3 による高品質2Dゲーム開発のための設定およびシーン分割アーキテクチャです。

---

## 1. メイン設定 (`src/main.ts`)

```typescript
import Phaser from 'phaser';
import { BootScene } from './scenes/BootScene';
import { PreloadScene } from './scenes/PreloadScene';
import { TitleScene } from './scenes/TitleScene';
import { GameScene } from './scenes/GameScene';
import { UIScene } from './scenes/UIScene';
import { GameOverScene } from './scenes/GameOverScene';

const config: Phaser.Types.Core.GameConfig = {
  type: Phaser.AUTO,
  parent: 'app',
  width: 800,
  height: 600,
  backgroundColor: '#0a0a16',
  scale: {
    mode: Phaser.Scale.FIT,
    autoCenter: Phaser.Scale.CENTER_BOTH,
  },
  physics: {
    default: 'arcade',
    arcade: {
      gravity: { x: 0, y: 0 }, // プラットフォーマーなら y: 800 など
      debug: false,
    },
  },
  scene: [BootScene, PreloadScene, TitleScene, GameScene, UIScene, GameOverScene],
};

new Phaser.Game(config);
```

---

## 2. ゲームフィール (Juice) の実装テクニック

ゲームのプレイ体験を劇的に向上させるための演出パターン：

### 画面揺れ (Camera Shake)
敵へのヒットや爆発時：
```typescript
this.cameras.main.shake(150, 0.015);
```

### 画面フラッシュ (Camera Flash)
ダメージを受けた際や強烈な一撃時：
```typescript
this.cameras.main.flash(100, 255, 255, 255);
```

### ヒットストップ (Micro Pause)
クリティカルヒットやボス撃破時のインパクト：
```typescript
this.physics.world.pause();
this.time.delayedCall(80, () => {
  this.physics.world.resume();
});
```

### パーティクルエフェクト
火花や爆発の飛散：
```typescript
const emitter = this.add.particles(x, y, 'spark', {
  speed: { min: -200, max: 200 },
  angle: { min: 0, max: 360 },
  scale: { start: 0.6, end: 0 },
  blendMode: 'ADD',
  lifespan: 400,
  maxParticles: 15,
});
```
