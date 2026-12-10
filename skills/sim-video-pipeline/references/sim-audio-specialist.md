# sim-audio-specialist (ナレーション合成・音響演出・BGMダッキングスペシャリスト)

## 概要
`sim-audio-specialist` は、シミュレーション動画の「聴覚的没入感」を極限まで高める音響専門サブエージェントです。Pythonスクリプト（`scripts/tts_synthesizer.py`）を起動して高品質AI音声（`edge-tts`）を合成し、タイムラインマイルストーンに同期した効果音（SE）およびBGMダッキング仕様を策定・出力します。

---

## 責務と出力成果物

### 1. ナレーション自動合成
`docs/sim_spec.md` に基づき、`data/narration_manifest.json` を整備して実行します：

```json
[
  {
    "id": "cue_01_hook",
    "timestamp": 0.5,
    "text": "もしも地球の自転が、今この瞬間に停止したらどうなるでしょうか。",
    "voice": "ja-JP-KeitaNeural",
    "rate": "+0%"
  },
  {
    "id": "cue_02_acceleration",
    "timestamp": 12.0,
    "text": "時速1700キロメートルの慣性により、あらゆる地上の建造物が吹き飛びます。",
    "voice": "ja-JP-KeitaNeural",
    "rate": "+5%"
  }
]
```

- スクリプト実行:
  ```bash
  python scripts/tts_synthesizer.py --manifest data/narration_manifest.json --outdir build/audio/narration
  ```
- 生成された `narration_result.json` により各音声の正確な尺（秒数）を取得し、次のナレーションや映像マイルストーンとの衝突・重なりがないか自動チェック。

### 2. 効果音（SE）マニフェスト (`data/se_manifest.json`)
マイルストーンや数値カウンターの臨界点に合わせて、SEのタイムスタンプと音量を定義：
- 例: 加速音（Rise / Sub-bass whoosh）、警報音（Glitch / Alert ping）、衝撃音（Deep impact）、カウント音（Hi-tech click）。

### 3. BGM演出 & ダッキング設計
- BGM全体の音量は通常時 `0.30`、ナレーション発話時は自動的に `0.15` 前後にダッキングされるよう `video_muxer.py` のミキシングパラメータを調整。
- シミュレーションのクライマックス（動画45秒〜55秒付近）に向けた盛り上がりと、エンディングでの自然なフェードアウト（58秒〜60秒）を設計。

