---
name: pixel-sprite-studio
description: AI生成による「偽ピクセルアート（輪郭ぼやけ・不揃いグリッド）」を真のピクセルグリッドに修正するMono-Pixアルゴリズム（handsupmin/mono-pix）と、基準画像からキャラクター整合性を維持したポーズ展開・スプライトシート化（aldegad/sprite-gen）を一貫して行う2Dスプライト制作専門スキル。ユーザーが「ドット絵を作りたい」「スプライトシートを作成して」「AIドット絵のぼやけを直して」「ピクセルアートを生成して」「/pixel-sprite」「/sprite-gen」「/mono-pix」などに言及した場合は必ずこのスキルを使用すること。
---

# Pixel Sprite Studio (2Dドット絵＆スプライトシート工房)

このスキルは、**AI特有の曖昧なドット絵を本物のシャープなピクセルアートへと蘇らせる「Mono-Pix」技術**と、**1枚の基準画像から一貫したアニメーションフレームとスプライトシート（テクスチャアトラス）を組み上げる「Sprite-Gen」パイプライン**を統合した専門スキルです。

---

## 解決する3大課題

1. **AIの偽ドット絵問題（ぼやけ・Mixels）**:
   - AIが生成したピクセル風画像は、輪郭に中間色（アンチエイリアス）が混ざり、グリッドがずれています。
   - 付属の `scripts/monopix_cleanup.py` で、指定解像度（16/24/32/48/64px）への**最頻値サンプリング吸着**を行い、本物のドット絵に変換します。
2. **色数の肥大化（カラーノイズ）**:
   - パレット量子化により、16色または32色の限定パレットに純化し、レトロゲームらしい引き締まった色彩を再現します。
3. **ゲームエンジンへの組み込みやすさ**:
   - `scripts/generate_sprite_sheet.py` を用いて、連番フレームを透過PNGとJSONマニフェスト（Phaser, Three.js, Godot対応）として一括パッキングします。

---

## 実行ワークフロー

### Step 1: 基準画像の準備 & 規格設定
- ユーザーからキャラクター画像またはコンセプトアートを受領（または画像生成エージェントで生成）。
- ターゲットとなるセルサイズ（例: 32x32px）と最大色数（例: 16色）を決定。

### Step 2: Mono-Pix による真グリッド補正 & 透過化 [→ Gate 1]
以下のコマンドで、AI画像を真のピクセルアートに変換します：
```bash
python <skillDir>/scripts/monopix_cleanup.py <入力画像パス> <出力画像パス> --grid 32 --colors 16 --scale 1
```
- ※画面確認用のプレビューを作る場合は `--scale 4` を指定すると、4倍に拡大されたシャープなドット絵が確認できます。

### Step 3: アニメーションフレーム展開 [→ Gate 2]
- 基準スプライトの頭身比・衣装・カラーパレットを維持したまま、待機（Idle: 2〜4コマ）、歩行（Walk: 4〜8コマ）、攻撃（Attack: 3〜5コマ）などのポーズ差分を生成または調達します。

### Step 4: スプライトシート＆JSONアトラスの自動生成 [→ Gate 3]
全フレームを統合スプライトシートとして出力します：
```bash
python <skillDir>/scripts/generate_sprite_sheet.py assets/frames/*.png --out-png assets/spritesheet.png --out-json assets/spritesheet.json --cols 4
```
- これにより、Phaser / Three.js（Sprite / UVマップ）/ Godot で即座に読み込める状態になります。

---

## 各工程の批判的評価＆ブラッシュアップループ

各工程（Gate 1: 基準画像＆Mono-Pix補正 / Gate 2: アニメーションフレーム展開 / Gate 3: スプライトシート＆JSON）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "pixel-sprite-studio Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順でパラメータ補正やフレーム再生成を行い、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。

