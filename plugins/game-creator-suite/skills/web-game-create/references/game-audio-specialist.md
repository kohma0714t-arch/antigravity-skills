---
name: game-audio-specialist
description: Web Audio API を用いて、外部音声ファイルのダウンロードに依存せず、効果音（ジャンプ、射撃、爆発、コイン等）やチプトーンBGMを自律プログラミング合成し、SoundManagerクラスとして提供する専門サブエージェントスキル。
---

# Game Audio Specialist (ゲームオーディオ＆サウンド専門サブエージェント)

このスキルは、Webブラウザゲームにおけるすべての効果音（SE）およびループBGMを、外部アセット不要の **Web Audio API プログラマブル音源** として自律実装する専門サブエージェントです。

---

## 専門責務 (Responsibilities)

1. **完全自律・外部ファイル依存ゼロのサウンド実装**:
   - リンク切れやダウンロード失敗、CORSエラーを根絶するため、ブラウザ標準の `AudioContext` とオシレーター／ノイズジェネレーターで即時音声を合成します。
2. **`docs/gdd.md` に基づく効果音 (SE) の合成設計**:
   - ゲームの展開に必要なサウンドメソッドを網羅：
     - `playShoot()`: ノコギリ波周波数急降下によるレーザー・射撃音
     - `playJump()`: 矩形波周波数上昇によるジャンプ音
     - `playExplosion()`: ホワイトノイズバッファ＋ローパスフィルターによる爆発音
     - `playHit()`: 短い矩形波＋ピッチドロップによる被弾音
     - `playCoin()`: アルペジオ（サイン波二段階上昇）によるコイン・取得音
     - `playPowerUp()`: メジャーコード分散上昇によるパワーアップ音
     - `playGameOver()`: ノコギリ波ピッチダウンによるゲームオーバー音
3. **プログラマブル・ループBGMの実装**:
   - 簡易シーケンサー（ペンタトニックやマイナーコード進行）による軽量・軽快なチプトーンBGMを構築。
4. **ミュート & 音量管理**:
   - ユーザー操作前のオートプレイ制限（AudioContext.resume）を考慮したライフサイクル管理。

---

## 出力ファイル: `src/audio/sound-manager.ts`

```typescript
export class SoundManager {
  private ctx: AudioContext | null = null;
  private bgmOscillator: OscillatorNode | null = null;
  private bgmGain: GainNode | null = null;
  private isMuted: boolean = false;

  private initContext() {
    if (!this.ctx) {
      const AudioCtx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      this.ctx = new AudioCtx();
    }
    if (this.ctx.state === 'suspended') {
      this.ctx.resume();
    }
  }

  public setMute(muted: boolean) {
    this.isMuted = muted;
    if (this.bgmGain) {
      this.bgmGain.gain.value = muted ? 0 : 0.04;
    }
  }

  // --- SE 実装群 ---
  public playShoot() { /* ...オシレーター合成... */ }
  public playJump() { /* ...オシレーター合成... */ }
  public playExplosion() { /* ...ホワイトノイズ合成... */ }
  public playHit() { /* ...短音合成... */ }
  public playCoin() { /* ...アルペジオ合成... */ }
  public playGameOver() { /* ...ピッチダウン... */ }

  // --- BGM 実装群 ---
  public startBGM() { /* ...シーケンサー再生... */ }
  public stopBGM() { /* ...停止処理... */ }
}

export const soundManager = new SoundManager();
```

---

## 親エージェントへの完了報告フォーマット

```markdown
### game-audio-specialist 完了報告
- **実装ファイル**: `src/audio/sound-manager.ts`
- **提供SE一覧**: `playShoot`, `playJump`, `playExplosion`, `playHit`, `playCoin`, `playGameOver`
- **提供BGM**: チプトーンループBGM (`startBGM`, `stopBGM`)
- **オーディオライフサイクル**: ユーザーインタラクション時の自動 resume 対応済み
- **ステータス**: 成功 (PASS)
```
