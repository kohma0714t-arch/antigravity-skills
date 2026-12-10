# Antigravity 有効スキル総合カタログ（全53件）

更新日: 2026-12-10  
対象ブランチ: `skills_new_2026_12`  
関連ドキュメント: [README.md](../README.md) / [dependencies.md](dependencies.md) / [design.md](design.md) / [skills_catalog.html](skills_catalog.html)

---

## 1. サマリー集計

現在有効化されているスキルは **全 53 件** です（本リポジトリ実体収録 28 件 ＋ 公式 `notion` プラグイン 12 件 ＋ ビルトイン標準 13 件）。

### 提供元別の内訳

| 提供元 | 件数 | リポジトリ収録 | 配置場所（グローバル環境） | 備考 |
|---|---:|:---:|---|---|
| `user`（ユーザー追加） | 11 | あり (`skills/`) | `~/.gemini/config/skills/` | デザイン・スライド・壁打ち・マネタイズ・Git・秘書・動画生成等 |
| `game-creator-suite` | 12 | あり (`plugins/game-creator-suite/`) | `~/.gemini/config/plugins/game-creator-suite/skills/` | 企画・物語・アート・2D/3D素材・Godot・Webゲーム一貫制作 |
| `webgame-creator-pack` | 3 | あり (`plugins/webgame-creator-pack/`) | `~/.gemini/config/plugins/webgame-creator-pack/skills/` | ゲーム企画/数値計算・ドット絵修正・Three.js最適化 |
| `app-dev-suite` | 2 | あり (`plugins/app-dev-suite/`) | `~/.gemini/config/plugins/app-dev-suite/skills/` | Expoモバイルアプリ・フルスタックWebアプリ構築 |
| `notion`（公式プラグイン） | 12 | なし（ガイドのみ） | `~/.gemini/config/plugins/notion/skills/` | マーケットプレイス公式導入（Notion MCP連携） |
| `builtin`（ビルトイン標準） | 13 | なし（ガイドのみ） | `~/.gemini/antigravity/builtin/skills/` | AGY管理・カスタマイズ・自動化・ワークフロー・Swarm |
| **合計** | **53** | **28** | | 直接呼び出し可: 49 / 自動・API系: 2 / `/swarm`内部専用: 2 |

### カテゴリ別の内訳

| No. | カテゴリ | 件数 | 主な用途 |
|---:|---|---:|---|
| 1 | ゲーム企画・ストーリー・デザイン | 5 | 企画壁打ち、GDD/spec策定、数値バランス、物語共創、アート規約 |
| 2 | ゲーム素材・アニメーション・マップ制作 | 5 | 2Dスプライト、4方向アニメ、マップ生成検証、ドット絵補正、Blender 3D |
| 3 | ゲーム実装（Godot / Web 2D・3D） | 5 | Godot 2D/3D、Phaser/Pixi 2D Webゲーム、Three.js 3D Webゲーム |
| 4 | アプリ・Web・UI・動画・プレゼン制作 | 7 | モバイル/Webアプリ構築、UIデザイン、Reveal.jsスライド、3Dシミュレーション動画、Rich UI |
| 5 | 開発支援・設計壁打ち・収益設計・Git・進捗管理 | 7 | 仕様・計画の徹底壁打ち、マネタイズ戦略＆UX設計、Gitコミット＆プッシュ、進捗要約、定期実行 |
| 6 | Notion 連携・ドキュメント・プロジェクト管理 | 12 | エンジニアリングWiki、ハンドブック、DB設計、会議準備、知識記録、仕様-実装同期、週報 |
| 7 | Antigravity 設定・拡張・プラグイン・Swarm管理 | 12 | AGYガイド、スキル/プラグイン作成・検索、設定移行、会話API、Swarm内部制御 |

---

## 2. 目的別クイック逆引きガイド

| やりたいこと | おすすめのスキル | 呼び出し例 |
|---|---|---|
| ゲームの企画・MVP仕様書を作りたい | `game-spec-architect` / `game-plan-director` | `/game-spec`, `/game-plan` |
| ゲームの物語・世界観・キャラを練りたい | `game-story-architect` | 「ゲームのストーリーを考えたい」 |
| ドット絵のぼやけ修正やスプライト展開をしたい | `pixel-sprite-studio` / `game-2d-asset-crafter` | `/pixel-sprite`, `/2d-asset-craft` |
| Godot 4.x で 2D / 3D ゲームを実装したい | `godot-2d-specialist` / `godot-3d-specialist` | `/godot-2d`, `/godot-3d` |
| ブラウザで動く 2D / 3D ゲームを作りたい | `web-game-create` / `web-3d-game-create` / `threejs-game-director` | `/game-create`, `/3d-game-create`, `/threejs-game` |
| フルスタック Web アプリを作りたい | `web-create` | `/web-create` |
| スマホアプリ（Expo / React Native）を作りたい | `lead-app-architect` | `/app-create`, `/expo-app-create` |
| アプリやゲームのマネタイズ・課金/広告を設計したい | `monetization-strategist` | `/monetize`, 「マネタイズを考えて」 |
| いつものデザインでプレゼンスライドを作りたい | `paper-cobalt-slides` | 「スライドを作って」「いつものデザインで」 |
| 縦型 3D シミュレーション動画を作りたい | `sim-video-pipeline` | `/sim-video` |
| 仕様や設計の甘い部分を徹底的に突いてほしい | `grill-me` / `grilling` | `/grill-me` |
| 変更を日本語コミットして GitHub へプッシュしたい | `git-commit-push` | 「コミットとプッシュをして」 |
| プロジェクトの進捗・変更履歴を報告用にまとめたい | `project-secretary` | `/secretary`, `/seacreter` |
| Notion でプロジェクト・Wiki・会議・週報を管理したい | `notion-set-up-my-project` / `notion-spec-to-implementation` 等 | 「Notionにプロジェクトを作って」 |
| 毎朝・毎週などの自動定期タスクを作りたい | `automation` | `/automation` |
| 新しいスキルを作りたい・外部から探したい | `skill-creator` / `find-skills` | 「〇〇のスキルを作って」「探して」 |

---

## 3. ゲーム制作スキル連携フロー

`game-creator-suite` 系のスキルは、上流の企画・ストーリーから下流の素材・実装まで自動でバトンを渡すパイプラインとして設計されています。

```mermaid
flowchart LR
    Spec["game-spec-architect (企画・GDD)"] --> Art["game-art-director (色・UI・質感規約)"]
    Spec -.-> Mon["monetization-strategist (条件付き収益設計)"]
    Story["game-story-architect (物語・設定)"] --> Extract["story-asset-extractor (素材マトリクス)"]
    Extract --> Art
    Art --> Asset2D["game-2d-asset-crafter (2D素材・シート)"]
    Art --> Blender["blender-asset-creator (3Dモデル)"]
    Asset2D --> Anim2D["character-2d-animator (4方向アニメ)"]
    Asset2D --> Map2D["topdown-2d-map-architect (マップ＆BFS検証)"]
    Anim2D --> Godot2D["godot-2d-specialist (Godot 2D実装)"]
    Map2D --> Godot2D
    Blender --> Godot3D["godot-3d-specialist (Godot 3D実装)"]
```

---

## 4. カテゴリ別スキル一覧（全53件）

### カテゴリ1：ゲーム企画・ストーリー・デザイン（5件）

| スキル名 | 提供元 | 概要 |
|---|---|---|
| `game-spec-architect` | `game-creator-suite` | ヒアリング主導のゲーム企画壁打ち・MVP仕様書（GDD/spec.md）・条件付きマネタイズ設計 |
| `game-plan-director` | `webgame-creator-pack` | ベテラン企画設計・戦闘数値バランス計算（`calc_balance.py`）・条件付き経済設計・進捗管理 |
| `game-story-architect` | `game-creator-suite` | 段階的ヒアリングで世界観・キャラ・ステージ連動プロットを共創 |
| `story-asset-extractor` | `game-creator-suite` | `story.md` から 2D/3D ビジュアル・背景・音・UI の全必要アセットを網羅抽出 |
| `game-art-director` | `game-creator-suite` | カラーパレット・UI/HUD・質感・VFX のビジュアル統一とデザイン規約策定 |

#### `game-spec-architect` — ゲーム仕様策定オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: ゲーム企画のアイデア壁打ちや要件定義から、実装可能な MVP 仕様書（GDD / `spec.md`）の策定、タスク分解までをヒアリング主導で推進する親オーケストレーターです。収益化ありの場合は条件付きで `spec-monetization-strategist` を起動し `docs/monetization.md` を策定します。
- **利用する場面**:
  - ざっくりしたゲームアイデアを具体的なルール・システムに落とし込みたいとき
  - 実装に着手する前に MVP の範囲とタスク一覧（GDD）を固めたいとき
- **トリガーワード / コマンド**: `ゲームを作りたい`, `ゲームの仕様書を作って`, `企画の壁打ちをして`, `ゲームのアイデアを相談したい`, `/game-spec`, `/gdd`
- **依存関係・連携スキル**: 内部サブエージェント（`spec-interviewer`, `spec-task-decomposer`, `spec-asset-analyzer`, 条件付き `spec-monetization-strategist`） / 後続連携：`game-art-director`, `godot-2d-specialist`, `godot-3d-specialist`, `monetization-strategist`

#### `game-plan-director` — 企画＆進行管理オーケストレーター
- **提供元**: `webgame-creator-pack`（`plugins/webgame-creator-pack/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: ベテランゲームプランナーの設計思考と自律開発・進捗管理ダッシュボードを統合した親ディレクタースキルです。コアループ設計、戦闘数値バランス計算（`calc_balance.py`）、条件付きゲーム内経済＆マネタイズ設計（`monetization-economist`）、Spec->Design->Build の進行管理を統括します。
- **利用する場面**:
  - 面白いコアループを設計しつつ、HP・攻撃力・成長曲線などの戦闘数値を計算で検証したいとき
  - 仕様策定から設計・実装までの進捗をダッシュボード形式で一貫管理したいとき
- **トリガーワード / コマンド**: `ゲームの企画を立てたい`, `仕様書を作って`, `数値バランスを計算して`, `ゲーム開発の進捗を管理して`, `/game-plan`, `/game-produce`
- **依存関係・連携スキル**: Python 3（標準ライブラリ：`calc_balance.py`） / 内部：`monetization-economist` / 後続連携：`threejs-game-director`, `pixel-sprite-studio`, `monetization-strategist`

#### `game-story-architect` — ゲームストーリー共創オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: ユーザーとの段階的なヒアリングを通じて、魅力的なストーリー、世界観、キャラクター設定、およびステージと連動したプロット（`story.md`）を共創・策定する親オーケストレータースキルです。
- **利用する場面**:
  - RPG やアドベンチャー、アクションゲームの世界観・設定・あらすじを対話しながら作りたいとき
  - ステージ進行と物語の起伏を対応づけた構成案をまとめたいとき
- **トリガーワード / コマンド**: `ゲームのストーリーを考えたい`, `シナリオを作って`, `ゲームの世界観を相談したい`, `物語を考えて`, `プロットを作成して`, `/game-story`, `/story-create`
- **依存関係・連携スキル**: 完了後 `story-asset-extractor` へ自動連携

#### `story-asset-extractor` — ストーリー起点アセット抽出オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 策定されたストーリー仕様書（`story.md`）やシナリオを読み解き、ゲーム制作に必要な全アセット（2D/3Dビジュアル、背景、アイテム、BGM/効果音、UI演出）を網羅的に洗い出し、2D/3D 両対応の詳細アセットマトリクスを作成します。
- **利用する場面**:
  - シナリオや設定書が完成し、実際に何の立ち絵・背景・SE・プロップが必要か漏れなくリストアップしたいとき
  - アセット制作の工数や優先度を整理したいとき
- **トリガーワード / コマンド**: `ストーリーから素材を洗い出して`, `必要なアセットを一覧化して`, `素材リストを作って`, `どんな素材が必要か教えて`, `アセット計画を作成して`, `/story-asset`, `/asset-extract`
- **依存関係・連携スキル**: `game-story-architect` 完了後に自動連携 / 後続連携：`game-art-director`

#### `game-art-director` — ゲームアートディレクション＆デザイン統括
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: ゲーム全体のビジュアル調和、カラーパレット、UI/HUD デザイン、質感、VFX を統括し、AI特有の安易な絵文字多用やチープな画一的デザインを徹底排除・監修するアートディレクションスキルです。
- **利用する場面**:
  - ゲーム開発の開始時や素材制作の前に、カラーパレット・フォント・UIルールなどのデザイン規約を策定したいとき
  - 画面全体の世界観や UI の見た目に統一感を持たせ、安っぽさを消したいとき
- **トリガーワード / コマンド**: `ゲームのデザインを決めたい`, `アートディレクションをして`, `カラーパレットを決めたい`, `UIを綺麗にしたい`, `世界観を統一したい`, `/game-art`, `/art-director`
- **依存関係・連携スキル**: 2D制作時は `game-2d-asset-crafter` へ規約を引き継ぎ、3D制作時は `blender-asset-creator` と連携

---

### カテゴリ2：ゲーム素材・アニメーション・マップ制作（5件）

| スキル名 | 提供元 | 概要 |
|---|---|---|
| `game-2d-asset-crafter` | `game-creator-suite` | 2D素材の切り出し・生成・二段階品質検証・スプライトシート化 |
| `character-2d-animator` | `game-creator-suite` | 4方向キャラクター連続コマ展開・ブレ自動検証・プレビューGIF/SpriteFrames出力 |
| `topdown-2d-map-architect` | `game-creator-suite` | トップダウン2Dマップ設計・BFS経路到達性＆接続整合性検証・TileMapLayer出力 |
| `pixel-sprite-studio` | `webgame-creator-pack` | Mono-Pix による偽ピクセルアート補正＆基準キャラからのポーズ展開・シート化 |
| `blender-asset-creator` | `game-creator-suite` | Blender 5.2 Python ヘッドレス自動モデリング＆Godot用自動コリジョン生成 |

#### `game-2d-asset-crafter` — 2D素材制作・自律反復検証オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 2Dゲーム用のキャラクター、スプライト、タイル、アイテム、UI などの素材について、既存デザイン画像からの切り出し・新規生成・二段階の品質検証・スプライトシート化を一貫して行う自律反復型スキルです。
- **利用する場面**:
  - 1枚のコンセプト画像からゲームに使えるパーツを切り出したり、不足素材を同じ画風で補完したりしたいとき
  - 透過処理やサイズ揃えを行い、エンジンに読み込めるスプライトシートへまとめたいとき
- **トリガーワード / コマンド**: `2Dゲームの素材を作りたい`, `デザイン画像から素材を抽出して`, `スプライトを切り出して`, `元デザインに合わせて素材を補完して`, `スプライトシートを作成して`, `/2d-asset-craft`, `/sprite-craft`
- **依存関係・連携スキル**: Python 3 + `Pillow` (`PIL`)、Antigravity `generate_image` / 完成後に `topdown-2d-map-architect`・`character-2d-animator` へ連携（`game-art-director` の規約を継承）

#### `character-2d-animator` — 2Dキャラアニメーション制作＆自律検証オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 基準スプライトからプレイヤー・敵モブ・NPC の待機・歩行・攻撃・被弾・ダッシュ・死亡などの 4方向連続コマを生成し、頭身ブレ・重心ジッター・ループ滑らかさを自動テストしたうえでプレビュー GIF や Godot 4.x `SpriteFrames` を出力します。
- **利用する場面**:
  - 静止画のキャラクターイラストから、ゲームで動かせる歩行・攻撃アニメーションを展開したいとき
  - コマ間のガタつきやサイズブレを自動チェックし、Godot で即再生できるリソースにしたいとき
- **トリガーワード / コマンド**: `キャラクターのアニメーションを作りたい`, `スプライトを動かして`, `歩行アニメーションを作成して`, `攻撃モーションを作って`, `敵のアニメーションを制作して`, `/character-anim`, `/2d-anim-craft`
- **依存関係・連携スキル**: Python 3 + `Pillow` (`PIL`) / 完成後 `godot-2d-specialist` へ自動連携

#### `topdown-2d-map-architect` — マップ・ステージ設計＆自律検証オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: タイル・壁・床・プロップ等の素材からトップダウン 2D マップを設計・生成します。幅優先探索（BFS）による経路到達性テストやタイル接続整合性を自動検証し、問題があれば合格するまで自律修正して Godot 4.x `TileMapLayer` やプレビュー画像を出力します。
- **利用する場面**:
  - 見下ろし型 RPG やダンジョン探索ゲームのステージ・マップをタイル素材から構築したいとき
  - スタートからゴールまで歩けるか、壁や床の継ぎ目が破綻していないかを自動で検証したいとき
- **トリガーワード / コマンド**: `トップダウンのマップを作りたい`, `ステージを作成して`, `ダンジョンを生成して`, `マップの構成をテストして`, `タイルマップを作って`, `/topdown-map`, `/map-craft`
- **依存関係・連携スキル**: Python 3 + `Pillow` (`PIL`) / 完成後 `godot-2d-specialist` へ自動連携

#### `pixel-sprite-studio` — 2Dドット絵＆スプライトシート工房
- **提供元**: `webgame-creator-pack`（`plugins/webgame-creator-pack/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: AI 生成画像にありがちな「輪郭ぼやけ・不揃いグリッド」の偽ピクセルアートを真のピクセルグリッドへ修正する Mono-Pix アルゴリズムと、基準画像から一貫性を保ったポーズ展開・スプライトシート化を一貫して行う専門スキルです。
- **利用する場面**:
  - 画像生成AIで作ったドット絵の滲みやサイズ不統一を綺麗なピクセル単位に直したいとき
  - ドット絵キャラの見た目を変えずにポーズ違いのスプライトシートを作りたいとき
- **トリガーワード / コマンド**: `ドット絵を作りたい`, `スプライトシートを作成して`, `AIドット絵のぼやけを直して`, `ピクセルアートを生成して`, `/pixel-sprite`, `/sprite-gen`, `/mono-pix`
- **依存関係・連携スキル**: Python 3 + `Pillow` (`PIL`) / `game-2d-asset-crafter` と補完連携

#### `blender-asset-creator` — Blender 3Dアセット制作＆連携オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Blender 5.2 を活用し、Python スクリプトによるヘッドレス 3D 自動モデリング・マテリアル設定・アニメーション・Godot 用自動コリジョン生成、および手動モデリング支援を行う 3D アセットオーケストレーターです。
- **利用する場面**:
  - プロシージャル／スクリプト制御で建物・プロップ・簡易キャラなどの `.blend` 3Dモデルを生成したいとき
  - Godot へそのまま持ち込める当たり判定（コリジョン）付きの 3D アセットを用意したいとき
- **トリガーワード / コマンド**: `Blenderでモデルを作りたい`, `3D素材を生成して`, `.blendを作成して`, `Blender Pythonで自動モデリング`, `3Dアセットを作成して`, `/blender-create`, `/blender-asset`
- **依存関係・連携スキル**: Blender 5.2 (`bpy`) / `godot-3d-specialist` と組み合わせて利用

---

### カテゴリ3：ゲーム実装（Godot / Web 2D・3D）（5件）

| スキル名 | 提供元 | 概要 |
|---|---|---|
| `godot-2d-specialist` | `game-creator-suite` | Godot 4.x 2Dゲーム専門開発（物理・ステートマシン・TileMapLayer・CLI自動検証） |
| `godot-3d-specialist` | `game-creator-suite` | Godot 4.x 3Dゲーム専門開発（SpringArm3D・`.blend`直接統合・CLI自動検証） |
| `web-game-create` | `game-creator-suite` | Phaser 3 / Pixi.js / Vite 主軸・5専門＋条件付きマネタイズ専門エージェントによるWeb 2Dゲーム構築 |
| `web-3d-game-create` | `game-creator-suite` | Three.js / Cannon-es / Rapier3D / TypeScript 主軸・5専門サブエージェントWeb 3D構築 |
| `threejs-game-director` | `webgame-creator-pack` | 1行アイデアからの即時3Dプロトタイプ構築＆フレーム落ち10大パターン自動最適化 |

#### `godot-2d-specialist` — Godot 2D専門開発オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Godot 4.x での 2D ゲーム（プラットフォーマー、トップダウン、パズル等）開発を専門に行います。`CharacterBody2D` 物理、ステートマシン、`TileMapLayer`、VFX、オーディオ管理、絵文字を排した洗練 UI、および CLI 自動検証を統括します。
- **利用する場面**:
  - Godot 4.x で本格的な 2D アクションやトップダウン RPG のゲームロジック・シーンを実装したいとき
  - 2D 当たり判定、移動物理、アニメーション切替、効果音連携をまとめて構築・検証したいとき
- **トリガーワード / コマンド**: `Godotで2Dゲームを作りたい`, `2Dゲームを実装して`, `2Dの当たり判定や物理を設定して`, `/godot-2d`
- **依存関係・連携スキル**: Godot 4.x CLI / `game-2d-asset-crafter`, `topdown-2d-map-architect`, `character-2d-animator` と自動連携

#### `godot-3d-specialist` — Godot 3D専門開発オーケストレーター
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Godot 4.x での 3D ゲーム（3Dアクション、TPS、探索、アリーナ等）開発を専門に行います。`CharacterBody3D`、三人称追従カメラ（`SpringArm3D`）、3D 物理、`.blend` ファイル直接統合、`WorldEnvironment` ライティング、3D VFX・音響、CLI 自動検証を統括します。
- **利用する場面**:
  - Godot 4.x で三人称アクションや 3D 探索ゲームを作りたいとき
  - `blender-asset-creator` 等で作った `.blend` モデルを 3D 空間に配置し、カメラやライティングを整えたいとき
- **トリガーワード / コマンド**: `Godotで3Dゲームを作りたい`, `3Dアクションを実装して`, `BlenderモデルをGodotの3D空間に配置して`, `/godot-3d`
- **依存関係・連携スキル**: Godot 4.x CLI / `blender-asset-creator`, `sim-video-pipeline` と連携

#### `web-game-create` — Web Game Creator (マルチサブエージェント・ゲーム制作)
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Phaser 3 / Pixi.js / Vite を主軸に、企画・GDD 策定から 5 つの専門サブエージェント（アセット・音響・ロジック・シーン・QA）および条件付きマネタイズ専門エージェント（`game-monetization-specialist`）を統括・ディスパッチし、ブラウザで動作する高品質な 2D Web ゲームを自律制作します。
- **利用する場面**:
  - インストール不要でブラウザからすぐ遊べる 2D アクション・シューティング・パズルゲームを作りたいとき
  - 企画から音・見た目・操作・収益導線・QA テストまで一式をマルチエージェントで完走させたいとき
- **トリガーワード / コマンド**: `/web-game-create`, `/game-create`, `Webゲームを作りたい`, `ブラウザゲームを作りたい`, `ゲームを作りたい`, `アクションゲームを作りたい`, `Phaserでゲーム`
- **依存関係・連携スキル**: Node.js / npm / Vite / Phaser 3 / TypeScript、Antigravity `generate_image` / 内部サブエージェント 6 職能 / 連携：`game-spec-architect`, `monetization-strategist`

#### `web-3d-game-create` — Web 3D Game Creator (マルチサブエージェント・3Dゲーム制作)
- **提供元**: `game-creator-suite`（`plugins/game-creator-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Three.js / Cannon-es（または Rapier3D）/ Vite / TypeScript を主軸に、企画・3D-GDD 策定から 5 つの専門 3D サブエージェント（3Dアセット・音響・ロジック・シーン・QA）を統括し、高品質な Web 3D ブラウザゲームを自律制作します。
- **利用する場面**:
  - TypeScript ＋ 物理エンジン付きの本格的な 3D ブラウザゲーム（TPS・FPS・ドライビング等）を設計段階から作りたいとき
  - 3D シーン構築・物理・音響・QA を専門サブエージェントに分担させて確実に仕上げたいとき
- **トリガーワード / コマンド**: `/web-3d-game-create`, `/3d-game-create`, `Web3Dゲームを作りたい`, `3Dブラウザゲームを作りたい`, `3Dゲームを作りたい`, `Three.jsでゲーム`, `三人称アクション`, `FPSゲーム`, `3Dドライビング`
- **依存関係・連携スキル**: Node.js / npm / Vite / Three.js / Cannon-es / **Polyfork MCP** (`polyfork:*`) / 連携：`threejs-game-director`

#### `threejs-game-director` — Three.js Game Director (3Dウェブゲーム制作オーケストレーター)
- **提供元**: `webgame-creator-pack`（`plugins/webgame-creator-pack/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 1行のアイデアから即座に動く 3D プロトタイプを構築し（3dviz-pro-max）、ゲームプレイ・グラフィック・UI・音響の 4 専門領域を統括するとともに、フレーム落ち 10 大パターンの自動検出・最適化までを一気通貫で実行する Three.js 開発ディレクターです。
- **利用する場面**:
  - 短いアイデアから最速で触れる 3D ブラウザゲームのプロトタイプを立ち上げたいとき
  - 既存の Three.js ゲームの描画負荷やフレームレート低下（GC・ドローコール過多等）を診断・最適化したいとき
- **トリガーワード / コマンド**: `Three.jsでゲームを作りたい`, `3Dブラウザゲームを制作して`, `Web 3Dゲームを作って`, `/threejs-game`, `/3d-webgame`, `/three-director`
- **依存関係・連携スキル**: Node.js / npm / Vite / Three.js / Cannon-es / 連携：`web-3d-game-create`, `game-plan-director`

---

### カテゴリ4：アプリ・Web・UI・動画・プレゼン制作（7件）

| スキル名 | 提供元 | 概要 |
|---|---|---|
| `lead-app-architect` | `app-dev-suite` | 仕様書策定から5専門＋条件付きマネタイズ専門統括で Expo / React Native アプリを構築 |
| `web-create` | `app-dev-suite` | 仕様〜デザイン・画像・課金UX・バックエンド・フロント・起動テストまで一貫構築 |
| `frontend-design` | `user` | AI テンプレ感を排除した意図的・個性的な UI/ビジュアル設計＆2段階ゲートレビュー |
| `paper-cobalt-slides` | `user` | ユーザー専用「Paper & Cobalt」デザインひな形で図解中心の 1HTML スライド作成（最優先） |
| `revealjs-presenter` | `user` | 汎用 Reveal.js HTML プレゼンテーション生成・構成＆レイアウト設計 |
| `sim-video-pipeline` | `user` | Godot 4.x 3Dオフスクリーン描画 ＋ edge-tts ＋ FFmpeg で縦型 3D シミュレーション動画生成 |
| `generative_ui` | `builtin` | チャット内インラインや Artifact でインタラクティブ HTML ウィジェットを描画 |

#### `lead-app-architect` — モバイルアプリ制作 親オーケストレーター
- **提供元**: `app-dev-suite`（`plugins/app-dev-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 仕様書（`spec.md` / `usecases.md`）の策定からプロジェクト初期化、5つの専門サブエージェント（アセット・型設計・ロジック・UI・QA）および収益化あり時の条件付きマネタイズ専門エージェント（`monetization-specialist`）を統括・ディスパッチし、Expo / React Native モバイルアプリを自律制作します。
- **利用する場面**:
  - iOS / Android 向けの本格的な React Native / Expo モバイルアプリを仕様決め・収益設計から実装・QA まで作りたいとき
- **トリガーワード / コマンド**: `/expo-app-create`, `/app-create`, `/lead-app-architect`, `Expoでアプリを作りたい`, `React Nativeでアプリを作りたい`, `スマホアプリを作りたい`, `本格的なモバイルアプリを開発したい`
- **依存関係・連携スキル**: Node.js / npm / Expo / React Native / TypeScript / Zod / Zustand / TanStack Query / NativeWind、Antigravity `generate_image` / 連携：`frontend-design`, `monetization-strategist`

#### `web-create` — フルスタックWebアプリ構築オーケストレーター
- **提供元**: `app-dev-suite`（`plugins/app-dev-suite/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: フルスタック Web アプリケーションのプロジェクトを、仕様策定からサブエージェントによるデザイン・画像生成・バックエンド・フロントエンド実装・起動テスト・自動修復（収益化あり時は `monetization-specialist` による課金/Stripe/クォータ設計含む）まで一貫して遂行します。
- **利用する場面**:
  - DB・API・フロントエンドが揃った新規 Web アプリを一から立ち上げて動作確認まで終わらせたいとき
  - 本格的な Web サービスの雛形〜MVP を収益化導線も含めてスピーディに構築したいとき
- **トリガーワード / コマンド**: `/web-create`, `新しくWebアプリを作りたい`, `プロジェクトの雛形を作りたい`
- **依存関係・連携スキル**: Node.js / npm / Next.js or Vite / Tailwind CSS / Prisma or Drizzle、Antigravity `generate_image` / 連携：`frontend-design`, `monetization-strategist`

#### `frontend-design` — フロントエンド・ビジュアルデザインガイド
- **提供元**: `user`（`skills/frontend-design/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 新規 UI 構築や既存 UI 刷新において、ありきたりな AI テンプレ感を徹底的に避け、対象ドメインに根差したカラーパレット・タイポグラフィ・レイアウト設計を行うスタジオ水準のデザインガイドです。Design Plan（Gate 1）と実装後レビュー（Gate 2）の独立評価ループも備えます。
- **利用する場面**:
  - ランディングページ、ダッシュボード、Web アプリの見た目を「テンプレっぽくない独自の質感」に仕上げたいとき
  - 既存画面の配色・文字組み・余白設計をプロ水準にリファインしたいとき
- **トリガーワード / コマンド**: `UIデザインを良くしたい`, `フロントエンドのデザインを作って`, `見た目をおしゃれに刷新して`
- **依存関係・連携スキル**: `web-create`, `lead-app-architect`, `generative_ui`

#### `paper-cobalt-slides` — Paper & Cobalt スライドひな形
- **提供元**: `user`（`skills/paper-cobalt-slides/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: ユーザー専用の Reveal.js デザインひな形「Paper & Cobalt」（青みのある白い紙面＋コバルトブルー1色、極太和文見出し、図解主導）で Web プレゼン資料を単一 HTML ファイルとして出力します。スライド作成依頼では `revealjs-presenter` より優先して適用されます。
- **利用する場面**:
  - 勉強会、技術発表、報告会などのスライド資料を「いつもの Paper & Cobalt スタイル」で作りたいとき
  - 箇条書きばかりではなく図解中心の読みやすい Reveal.js 資料を 1 ファイルで持ち運びたいとき
- **トリガーワード / コマンド**: `スライドを作って`, `プレゼン資料を作って`, `Reveal.jsで資料`, `いつものデザインで`, `このデザインで`
- **依存関係・連携スキル**: ブラウザ / Reveal.js / `revealjs-presenter` より優先

#### `revealjs-presenter` — RevealJS 汎用プレゼン資料生成
- **提供元**: `user`（`skills/revealjs-presenter/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 汎用的な Reveal.js HTML プレゼンテーションを作成するスキルです。スライド構成、見やすいレイアウト、タイポグラフィ、ビジュアル表現の設計を支援します。
- **利用する場面**:
  - 「Paper & Cobalt」以外の別テーマや英語ピッチデッキなど、汎用的な Reveal.js スライドを作りたいとき
- **トリガーワード / コマンド**: `RevealJSプレゼンを作って`, `英語ピッチ資料をReveal.jsで作成`
- **依存関係・連携スキル**: ブラウザ / Reveal.js / `paper-cobalt-slides` と使い分け

#### `sim-video-pipeline` — 3Dシミュレーション動画生成親オーケストレーター
- **提供元**: `user`（`skills/sim-video-pipeline/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Godot 4.x による確定論的 3D オフスクリーン描画、`edge-tts` による AI 音声合成、Python ＋ FFmpeg による多重トラック高画質エンコードを統合し、時間加速・スケール比較・タイムラプス・カウントダウン等の高品質な縦型 3D シミュレーション動画を自動生成します。
- **利用する場面**:
  - ショート動画（縦型）向けに、3D 物理・天体・都市成長・時間加速などの解説シミュレーション動画を作りたいとき
  - 映像レンダリングからナレーション合成・最終 MP4 出力までを自動化したいとき
- **トリガーワード / コマンド**: `シミュレーション動画を作りたい`, `時間加速動画を作成して`, `Godotで動画を作って`, `3Dタイムラプス動画`, `スケール比較動画`, `/sim-video`, `/sim-pipeline`
- **依存関係・連携スキル**: Python 3 + `edge-tts` + Godot 4.x CLI + FFmpeg / 連携：`godot-3d-specialist`

#### `generative_ui` — リッチインタラクティブ HTML ウィジェット描画
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 通常のテキストや Markdown だけでは表現しにくい図解、データ可視化、インタラクティブ操作パネル、学習用ウォークスルーなどを、チャット内インラインまたはスタンドアロン Artifact のリッチ HTML ウィジェットとして描画するスキルです。
- **利用する場面**:
  - スライダーやボタンでパラメータを動かしながら仕組みを確認できるインタラクティブな図解を出したいとき
  - グラフ・計算シミュレーター・視覚的チャートを会話内で直接見てもらいたいとき
- **トリガーワード / コマンド**: `インタラクティブな図解を出して`, `動くグラフで見せて`, `ウィジェットで可視化して`
- **依存関係・連携スキル**: `frontend-design`

---

### カテゴリ5：開発支援・設計壁打ち・収益設計・Git・進捗管理（7件）

| スキル名 | 提供元 | 概要 |
|---|---|---|
| `monetization-strategist` | `user` | アプリ・ゲームのマネタイズ戦略・導線UX・ゲーム内経済・KPI試算を `docs/monetization.md` へ策定 |
| `grill-me` | `user` | 深いインタビュー形式で計画・アーキテクチャ・仕様を徹底的に研ぎ澄ます |
| `grilling` | `user` | 計画・意思決定・アイデアの前提や甘さを容赦なくストレステストする |
| `git-commit-push` | `user` | 変更確認・ステージング・日本語 Conventional Commits・GitHub プッシュを一括実行 |
| `project-secretary` | `user` | 最近の変更・gitログ/diff・会話文脈をビジネス調で要約し進捗報告を作成 |
| `automation` | `builtin` | 定期実行・スケジュールされたバックグラウンド自動化タスクを対話形式で設計 |
| `run-workflow` | `builtin` | `run_workflow` ツール用の Python 動的マルチエージェントオーケストレーション記述ガイド |

#### `monetization-strategist` — マネタイズ戦略＆UX設計スペシャリスト
- **提供元**: `user`（`skills/monetization-strategist/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: モバイルアプリ（Expo/React Native）、Web/SaaS、Web ブラウザゲーム、ゲーム企画向けに、収益モデル選定（IAP/サブスク・広告・Web決済/Stripe・ゲーム内経済）、SKU・価格設計、ペイウォール/広告 UX、KPI/LTV 試算、ストア規約＆日本法規チェック、実装エージェント向け引き継ぎ契約を **`docs/monetization.md`** として策定する戦略・UX 設計特化スキルです。
- **利用する場面**:
  - アプリやゲームの収益化モデル・価格設定・広告配置をゼロから相談・設計したいとき
  - Pay-to-Win やダークパターンを排除しつつ LTV を高める導線と法務/ストア規約チェックを行いたいとき
- **トリガーワード / コマンド**: `マネタイズを考えて`, `収益化設計をして`, `課金モデルを相談したい`, `広告配置を設計して`, `ペイウォールを考えて`, `ゲーム内経済を設計して`, `/monetize`, `/monetization`
- **依存関係・連携スキル**: `lead-app-architect`, `web-create`, `web-game-create`, `game-spec-architect`, `game-plan-director`

#### `grill-me` — Deep Interview & Spec Design
- **提供元**: `user`（`skills/grill-me/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 容赦ない深掘りインタビューを通じて、計画・アーキテクチャ・仕様書の曖昧な点を洗い出し、実装前に要件を完全に明確化する壁打ちスキルです。
- **利用する場面**:
  - 実装を始める前に、抜け漏れやエッジケースがないか質問攻めにしてもらって仕様を固めたいとき
  - アーキテクチャ方針の妥当性を対話で徹底検証したいとき
- **トリガーワード / コマンド**: `/grill-me`, `仕様を深掘りして質問してほしい`, `設計を詰める壁打ちをして`
- **依存関係・連携スキル**: `grilling`

#### `grilling` — アイデア・意思決定のストレステスト
- **提供元**: `user`（`skills/grilling/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 計画、意思決定、アイデアの前提や根拠に対して鋭い質問を投げかけ、思考の甘さやリスクを徹底的にあぶり出すストレステスト用スキルです。
- **利用する場面**:
  - 自分のアイデアや意思決定に反論・批判的視点を入れてもらい、本当に筋が良いか試したいとき
- **トリガーワード / コマンド**: `grill`, `アイデアを厳しく検証して`, `計画の穴を突いてほしい`
- **依存関係・連携スキル**: `grill-me`

#### `git-commit-push` — Git Commit & Push ワークフロー
- **提供元**: `user`（`skills/git-commit-push/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Git リポジトリの変更差分確認、ステージング、日本語による Conventional Commits 形式のコミットメッセージ作成、ユーザー確認、コミット、および GitHub（リモートリポジトリ）への安全なプッシュを一連の流れで実行します。
- **利用する場面**:
  - 実装やドキュメント修正が一区切りつき、変更内容を整理して綺麗に GitHub へ反映したいとき
- **トリガーワード / コマンド**: `GitHubにプッシュして`, `コミットして`, `変更をプッシュ`, `git push`, `/git-push`, `コミットとプッシュをして`, `GitHubへ反映して`
- **依存関係・連携スキル**: Git CLI / `project-secretary`

#### `project-secretary` — プロジェクト秘書
- **提供元**: `user`（`skills/project-secretary/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 最近のファイル変更、git のログ／差分（diff）、および会話の文脈を統合し、ビジネスライクなトーンでプロジェクトの進捗状況や実施事項を要約・記録するスキルです。
- **利用する場面**:
  - 「今日どこまで進んだか」「直近で何を変更したか」を上司やチームへ共有できる日報・進捗サマリーにしたいとき
  - 久々に開いたプロジェクトの現状と作業履歴を整理したいとき
- **トリガーワード / コマンド**: `/seacreter`, `seacreter`, `/secretary`, `secretary`, `プロジェクトを要約して`, `やったことをまとめて`, `進捗レポートを出して`
- **依存関係・連携スキル**: Python 3 + Git CLI（`scripts/summarize.py`） / `git-commit-push`

#### `automation` — スケジュール自動化ガイド
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 「毎朝メールを要約する」「毎週月曜日に ToDo リストを送る」といった定期実行・スケジュール型のバックグラウンド自動化タスクを、対話形式で設計・作成するためのガイドスキルです。
- **利用する場面**:
  - 指定時刻や曜日ごとに自動で動く定例レポート・チェック処理を組みたいとき
- **トリガーワード / コマンド**: `/automation`, `毎朝〇〇を自動実行して`, `定期タスクを設定したい`
- **依存関係・連携スキル**: Antigravity `schedule` ツール / `run-workflow`

#### `run-workflow` — 動的 Python マルチエージェントワークフロー
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: `run_workflow` ツールを使い、`agent`・`parallel`・`pipeline`・`phase` などのプリミティブを組み合わせて多数のエージェントを並列／段階実行・集約する Python ワークフロースクリプトの書き方と実行ガイドです。
- **利用する場面**:
  - 多数のファイル・モジュール・バグ・レビュー観点に対してエージェントを一斉ファンアウトし、結果を集約・比較したいとき
  - ステージごとに前段の出力を次段へ渡す自動パイプラインをコードで制御したいとき
- **トリガーワード / コマンド**: `ワークフローを実行して`, `複数ファイルに並列でエージェントを走らせて`
- **依存関係・連携スキル**: Antigravity `run_workflow` ツール / `automation`

---

### カテゴリ6：Notion 連携・ドキュメント・プロジェクト管理（12件）

マーケットプレイス公式プラグイン `notion` に含まれ、`notion_notion` MCP サーバー（Notion アカウント認証連携）を通じて動作します。

| スキル名 | 提供元 | 概要 |
|---|---|---|
| `notion-setup` | `notion` | エージェントがユーザーの好みや作業位置を記憶できるよう Notion を初期設定 |
| `notion-set-up-my-project` | `notion` | タスク・ドキュメント・議事録を備えたプロジェクトホームを Notion に作成 |
| `notion-spec-to-implementation` | `notion` | Notion の仕様書から実装計画・リンク済みタスク・根拠付き進捗更新を生成 |
| `notion-build-my-engineering-wiki` | `notion` | 技術資料や会話文脈からパーソナライズされたエンジニアリング Wiki ホームを構築 |
| `notion-create-my-team-handbook` | `notion` | 散在する業務手順やドキュメントを統合しチームハンドブックを Notion に構築 |
| `notion-database-designer` | `notion` | 散在メモや定期業務から要件に合うトラッカー用 Notion データベース＆ビューを設計 |
| `notion-knowledge-capture` | `notion` | 会話やメモを Wiki・手順書・FAQ・決定記録・振り返りとして Notion へ保存 |
| `notion-meeting-prep` | `notion` | Notion 文脈と調査に基づきアジェンダ・事前資料・会議結果記録を作成 |
| `notion-research-documentation` | `notion` | Notion 内横断検索（＋外部調査）により引用付き比較レポート・調査資料を統合作成 |
| `notion-weekly-project-digest` | `notion` | Notion 内のタスク・決定事項・ブロッカーの期間比較から根拠付き週次レポートを作成 |
| `notion-plan-marketing-campaigns` | `notion` | キャンペーン企画・コンテンツ案・制作進行カレンダーを Notion で体系化 |
| `notion-organize-my-semester` | `notion` | 講義ノート・シラバス・課題から学期全体の学習デスクを Notion に整理 |

#### `notion-setup` — Notion エージェント連携初期設定
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: エージェントがユーザーの好み・作業コンテキストを記憶し、前回の続きからスムーズに作業を再開できるよう Notion 環境を初期セットアップします。
- **利用する場面**: Notion 連携を導入した直後に、AI 作業用のベースページや基本設定を整えたいとき
- **トリガーワード / コマンド**: `Notionの初期設定をして`, `notion setup`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`) + Notion アカウント認証

#### `notion-set-up-my-project` — Notion プロジェクトホーム立ち上げ
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: タスク・ドキュメント・議事録を備えた初期プロジェクトホームを Notion に構築し、チーム確認や Projects データベースとの紐付けを支援します。
- **利用する場面**: 新しい開発プロジェクトを Notion 上に立ち上げ、タスクや議事録の受け皿を作りたいとき
- **トリガーワード / コマンド**: `Notionにプロジェクトを作って`, `プロジェクトホームを立ち上げて`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`) / 連携：`notion-spec-to-implementation`, `notion-weekly-project-digest`

#### `notion-spec-to-implementation` — Notion 仕様書から実装計画・進捗同期
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Notion 上のプロダクト／技術仕様書（Spec）を読み込み、実装計画・リンクされたタスク分割・根拠付きの進捗アップデートへ変換します。仕様変更時の実装追従確認にも利用します。
- **利用する場面**: Notion に書いた仕様書をベースに実装タスクを分解・着工し、実装状況を Notion へ同期したいとき
- **トリガーワード / コマンド**: `Notionの仕様書から実装計画を作って`, `仕様変更をタスクへ反映して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`) / 連携：`lead-app-architect`, `web-create`, `notion-set-up-my-project`

#### `notion-build-my-engineering-wiki` — エンジニアリング Wiki 構築
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 技術ドキュメント・プロジェクト文脈・チャット・連携ソースから、個人またはチーム向けのエンジニアリング Wiki ホームと現在の作業ビューを構築します。
- **利用する場面**: 開発環境や設計ドキュメントが散らばっており、Notion に技術 Wiki の玄関口を作りたいとき
- **トリガーワード / コマンド**: `NotionにエンジニアリングWikiを作って`, `技術ドキュメントを整理して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-create-my-team-handbook` — チームハンドブック作成
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 散在する業務プロセス、チーム資料、リクエスト、会話文脈から、手順の探しやすさとメンテナー明記・関連リクエスト追跡を備えたチームハンドブックを作成します。
- **利用する場面**: チームのオンボーディング資料や運用ルールを Notion 上のハンドブックにまとめたいとき
- **トリガーワード / コマンド**: `Notionでチームハンドブックを作って`, `業務手順書を体系化して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-database-designer` — Notion データベース／トラッカー設計
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 散在するメモや定型業務をもとに、要件に最適なプロパティ（フィールド）構成とビューを備えた Notion トラッカー（リクエスト管理・コンテンツ計画・チーム業務管理）を新規設計・改善します。
- **利用する場面**: 新しい管理用データベースをどんなカラム・ステータス・ビューで作るべきか設計したいとき
- **トリガーワード / コマンド**: `Notionのデータベースを設計して`, `タスク管理DBを改善して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-knowledge-capture` — 会話・メモの Notion ナレッジ記録
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 会話内容や提供されたメモを整理し、持続的なナレッジ（Wiki ページ、How-to ガイド、FAQ、意思決定記録〔ADR〕、振り返り）として Notion に保存・更新します。
- **利用する場面**: チャットで決まった設計判断や解決したトラブル手順を、再利用可能なドキュメントとして Notion に残したいとき
- **トリガーワード / コマンド**: `この決定をNotionにまとめて`, `手順書としてNotionへ保存して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-meeting-prep` — 会議アジェンダ・事前資料＆議事整理
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Notion の文脈と関連調査を用いて、次回会議のアジェンダ、社内事前資料（Pre-read）、意思決定ブリーフを準備し、会議後の結果更新まで支援します。
- **利用する場面**: 定例会議や意思決定ミーティングの前に、過去経緯を踏まえたアジェンダと論点メモを作りたいとき
- **トリガーワード / コマンド**: `次の会議のアジェンダをNotionで作って`, `会議の事前資料を準備して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-research-documentation` — Notion 横断リサーチ＆統合レポート
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Notion 内の複数ソースを横断検索し（必要に応じて外部調査も併用）、引用元付きの比較資料・要約ブリーフ・調査レポートを統合作成します。
- **利用する場面**: Notion 内のあちこちに散らばる過去資料を横断調査して比較・統合レポートを作りたいとき
- **トリガーワード / コマンド**: `Notion内を横断調査してレポートにして`, `過去の関連ドキュメントを比較まとめて`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-weekly-project-digest` — 週次プロジェクト進捗ダイジェスト
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Notion 内の対象期間におけるタスク・決定事項・ブロッカーの変化を比較し、根拠付きの週次プロジェクト／チーム進捗レポートを作成します。
- **利用する場面**: 毎週の定例報告向けに、今週完了した項目・決定事項・課題を Notion データから自動集計したいとき
- **トリガーワード / コマンド**: `今週のプロジェクト週報をNotionから作って`, `週次ダイジェストを出して`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`) / `project-secretary`

#### `notion-plan-marketing-campaigns` — マーケティング施策・制作進行計画
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: キャンペーンブリーフ、コンテンツアイデア、制作タスクを Notion 上で構造化し、コンテンツカレンダーや制作進行管理を構築します。
- **利用する場面**: アプリやゲームのリリース告知・SNS・記事発信スケジュールを Notion で計画したいとき
- **トリガーワード / コマンド**: `Notionでマーケティング計画を作って`, `コンテンツカレンダーを組んで`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

#### `notion-organize-my-semester` — 学期・学習スケジュール整理
- **提供元**: `notion`（公式プラグイン） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 講義ノート、シラバス、課題情報やチャット文脈から、学期全体の科目整理と提出期限の把握がしやすい学習ホームを Notion に作成します。
- **利用する場面**: 新学期の履修科目・課題締切・ノート置き場を Notion に一括整備したいとき
- **トリガーワード / コマンド**: `今学期のNotion学習ページを整理して`, `シラバスから課題一覧を作って`
- **依存関係・連携スキル**: Notion MCP (`notion_notion`)

---

### カテゴリ7：Antigravity 設定・拡張・プラグイン・Swarm管理（12件）

| スキル名 | 提供元 | 種別 | 概要 |
|---|---|---|---|
| `antigravity-guide` | `builtin` | 直接 | AGY CLI / 2.0 / IDE / Python SDK / ショートカットの総合ガイド |
| `agy-customizations` | `builtin` | 直接 | スキル・ルール・プラグイン・フック・MCP の優先順位と作成リファレンス |
| `find-skills` | `user` | 直接 | 目的に合う外部のインストール可能なスキルを検索・紹介 |
| `skill-creator` | `user` | 直接 | スキルの新規作成・改修・eval ベンチマーク・トリガー精度最適化 |
| `plugin` | `builtin` | 直接 | プラグインの有効化・無効化・導入・新規作成・パッケージ化 |
| `mcp-app-development` | `builtin` | 直接 | 対話UI付き MCP Apps の開発・テーマ設定・パッケージ化・デバッグ |
| `migrate-agent-settings` | `builtin` | 直接 | Claude Code / Codex / Cursor / Gemini CLI 設定を AGY プラグインへ移行 |
| `migrate-workflows` | `builtin` | 直接 | 旧形式ワークフローを検出し `SKILL.md` へ自動移行＆旧ファイルアーカイブ |
| `conversations` | `builtin` | 自動/API | ローカル Antigravity 会話を HTTP+JSON で作成・一覧・改名・整理・削除 |
| `ui-plugin-navigation` | `builtin` | 自動/API | 現在の作業に合う UI プラグインパネルを検出し開閉ピルを提示 |
| `swarm_pane` | `builtin` | 内部専用 | `/swarm` コーディネーター専用：Swarm UI Overview の記述ガイド |
| `swarm_monitor` | `builtin` | 内部専用 | `/swarm` 監視ワーカー専用：タイマーによる停滞検知と復帰支援ガイド |

#### `antigravity-guide` — Google Antigravity (AGY) 総合ガイド＆サイトマップ
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Google Antigravity（`agy` CLI、Antigravity 2.0、Antigravity IDE、Python SDK、スラッシュコマンド、キーバインド、各種カスタマイズ機構）の使い方・設定・構成を網羅した公式リファレンス＆サイトマップです。
- **利用する場面**: Antigravity 自体の機能、CLI オプション、IDE の使い方や設定方法を調べたいとき
- **トリガーワード / コマンド**: `Antigravityの使い方を教えて`, `agy CLIについて`, `AGYのショートカットを知りたい`
- **依存関係・連携スキル**: `agy-customizations`, `plugin`

#### `agy-customizations` — Antigravity カスタマイズシステムガイド
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Antigravity のカスタマイズ機能（スキル、ルール、プラグイン、フック、MCP サーバー）がどのように探索され、どの優先順位で読み込まれるかの仕組みを解説し、スタンドアロンでの作成を案内します。
- **利用する場面**:
  - スキルやルールがどの階層から読み込まれるか、上書き優先順位がどうなっているか知りたいとき
  - プラグイン化しない単体のスキル・ルール・フック・MCP 設定を追加したいとき
- **トリガーワード / コマンド**: `ルールの優先順位を教えて`, `スキルやフックの仕組みは？`, `MCPサーバーを追加したい`
- **依存関係・連携スキル**: `plugin`, `skill-creator`

#### `find-skills` — 外部スキル検索・発見ガイド
- **提供元**: `user`（`skills/find-skills/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 「〇〇をやるにはどうすればいい？」「〇〇用のスキルを探して」といった要望に対し、拡張機能としてインストール可能な既存スキルを検索・提案するスキルです。
- **利用する場面**: 自分で新しく作る前に、すでに使える外部スキルが存在しないか調べたいとき
- **トリガーワード / コマンド**: `find a skill for ...`, `〇〇できるスキルを探して`, `おすすめのスキルはある？`
- **依存関係・連携スキル**: `skill-creator`, `plugin`

#### `skill-creator` — スキル設計・評価・最適化スタジオ
- **提供元**: `user`（`skills/skill-creator/` 収録） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: 新規スキルの作成、既存スキルの改善、eval テストを用いた動作評価・分散ベンチマーク分析、および発火率を高めるための `description` トリガー最適化を行うスキルです。
- **利用する場面**:
  - 定型作業を再利用可能なオリジナルスキル（`SKILL.md`）として作り込みたいとき
  - 既存スキルが意図通りに発火しないため、eval を回して説明文や手順を改善したいとき
- **トリガーワード / コマンド**: `新しいスキルを作りたい`, `既存スキルを改善して`, `スキルのevalテストを実行して`
- **依存関係・連携スキル**: Python 3 + `PyYAML`（`quick_validate.py`） / 連携：`agy-customizations`, `find-skills`

#### `plugin` — プラグイン管理・パッケージング
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: スキル・エージェント・ルール・MCP サーバー・フックをひとまとめにした単位である「プラグイン」の有効化・無効化・インストール・アンインストール、および新規プラグインの作成・パッケージ化を案内します。
- **利用する場面**:
  - 既存のプラグインを有効／無効に切り替えたいとき（例：`vercel-plugin` の ON/OFF など）
  - 複数のスキルやルールを 1 つのプラグインとして配布・管理できる形にまとめたいとき
- **トリガーワード / コマンド**: `/plugin`, `プラグインを有効化したい`, `新しいプラグインを作りたい`
- **依存関係・連携スキル**: `agy-customizations`, `migrate-agent-settings`

#### `mcp-app-development` — MCP Apps 開発・デバッグガイド
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: ツールの実行結果を会話内・サイドペイン・サイドバー全画面の対話的 UI として描画する「MCP Apps」の構築、テーマ対応、プラグインとしてのパッケージ化、および表示・動作不良のデバッグを支援します。
- **利用する場面**:
  - 自作 MCP サーバーのツール出力にリッチな専用 UI パネルを付けたいとき
  - MCP App が正しくレンダリングされない・テーマが合わない問題を調査したいとき
- **トリガーワード / コマンド**: `MCP Appを作りたい`, `MCPツールにUIを追加して`, `MCP Appの表示崩れをデバッグして`
- **依存関係・連携スキル**: `plugin`, `ui-plugin-navigation`

#### `migrate-agent-settings` — 他エージェント設定のプラグイン移行
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: Claude Code、Codex、Cursor、Gemini CLI などの他社・他ツールで使っていた MCP サーバー、スキル、スラッシュコマンド、サブエージェント、指示ファイルを読み込み、1つの新しい Antigravity プラグインへ移行します。
- **利用する場面**: Cursor や Claude Code で育てていた設定資産をそのまま Antigravity に持ち込みたいとき
- **トリガーワード / コマンド**: `Cursorの設定を移行したい`, `Claude Codeのスキルを取り込んで`
- **依存関係・連携スキル**: `plugin`, `migrate-workflows`

#### `migrate-workflows` — レガシーワークフローからスキルへの自動移行
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 直接呼び出し可
- **概要・説明**: グローバルやワークスペース設定に残っている旧形式のワークフロー定義ファイルをスキャンし、モダンな `SKILL.md` 形式へ自動変換したうえで、旧ファイルを安全にアーカイブします。
- **利用する場面**: 以前作成した `.agent/workflows` などの古いワークフロー定義を最新のスキル形式へ整理・統一したいとき
- **トリガーワード / コマンド**: `古いワークフローをスキルに移行して`, `レガシーワークフローを変換して`
- **依存関係・連携スキル**: `migrate-agent-settings`, `agy-customizations`

#### `conversations` — Conversations HTTP+JSON API 操作
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 自動・API系（`disable-slash-command: true`）
- **概要・説明**: ローカルの Antigravity 会話を HTTP+JSON API 経由でプログラム操作するためのスキルです。新規会話の作成（初期プロンプト付き）、一覧取得、メタデータ・実行状態の確認、改名、アーカイブ、ピン留め、スター、タグ付け、グループ化、削除に対応します。
- **利用する場面**:
  - 現在の会話や過去の会話一覧をスクリプトや指示から整理・改名・アーカイブしたいとき
  - サブエージェント以外の経路から別会話をプログラム的に起動・監視したいとき
- **トリガーワード / コマンド**: `会話一覧を取得して`, `この会話をリネームして`, `古い会話をアーカイブして`（スラッシュコマンド無効）
- **依存関係・連携スキル**: Antigravity ローカル Conversations API / `automation`

#### `ui-plugin-navigation` — UI プラグインパネル案内
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: 自動・API系（`disable-slash-command: true`）
- **概要・説明**: 現在の作業内容に関連する UI プラグインパネルを検出し、チャット内にワンクリックでサイドペインを開閉できるピル（ボタン）を表示するためのスキルです。
- **利用する場面**: ユーザーが新しい UI プラグインペインを有効化した直後や、専用パネルを開くと作業が捗る場面でエージェントが自動使用
- **トリガーワード / コマンド**: 自動判定（スラッシュコマンド無効）
- **依存関係・連携スキル**: `mcp-app-development`, `plugin`

#### `swarm_pane` — Swarm UI Overview 記述ガイド
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: `/swarm` 内部専用（`disable-slash-command: true`）
- **概要・説明**: アクティブな `/swarm` セッションのコーディネーター専用スキルです。Swarm UI の Overview ペインに目標、作業グループ、スクリーンショット時系列を正しく表示するための記述仕様を提供します。
- **利用する場面**: `/swarm` セッションで最初のワーカーを追加・指示する前にコーディネーターが自動参照（通常会話では不使用）
- **トリガーワード / コマンド**: `/swarm` セッション内部専用
- **依存関係・連携スキル**: `swarm_monitor`

#### `swarm_monitor` — Swarm 停滞監視ワーカーガイド
- **提供元**: `builtin`（ビルトイン標準） ｜ **呼び出し種別**: `/swarm` 内部専用（`disable-slash-command: true`）
- **概要・説明**: `/swarm` において「監視役（monitor）」として起動されたワーカー専用スキルです。タイマーを用いてスウォーム全体の停滞を定期チェックし、止まっている原因を解消できるメンバーへ復帰を促します。
- **利用する場面**: `/swarm` の監視役ワーカーとしてブリーフされたエージェントのみが実行（コーディネーターや通常ワーカー・通常会話では不使用）
- **トリガーワード / コマンド**: `/swarm` 監視ワーカー内部専用
- **依存関係・連携スキル**: `swarm_pane`

---

## 5. 類似スキルの使い分け早見表

| 比較対象 | 優先・推奨ケース | もう一方を選ぶケース |
|---|---|---|
| **`paper-cobalt-slides`** vs **`revealjs-presenter`** | 通常の日本語スライド・資料作成は **`paper-cobalt-slides`** を最優先（ユーザー専用デザイン） | コバルト青白以外の汎用レイアウトや別テーマを明示指定したい場合は **`revealjs-presenter`** |
| **`web-3d-game-create`** vs **`threejs-game-director`** | 3D-GDD 策定＋5専門サブエージェントによる段階的・網羅的な Web3D 制作は **`web-3d-game-create`** | 1行アイデアからの高速プロトタイプ構築やフレーム落ち10大パターン診断・最適化を重視する場合は **`threejs-game-director`** |
| **`game-spec-architect`** vs **`game-plan-director`** | ヒアリング重視で MVP 仕様書（GDD/`spec.md`）とタスク分解を固めたい場合は **`game-spec-architect`** | 戦闘数値バランス計算（`calc_balance.py`）や Spec->Design->Build 進捗ダッシュボードまで統括したい場合は **`game-plan-director`** |
| **`grill-me`** vs **`grilling`** | 実装前の要件・仕様・アーキテクチャを網羅インタビューで詳細化したい場合は **`grill-me`** | 計画や意思決定の前提・甘さを短時間で厳しくストレステストしたい場合は **`grilling`** |

---

## 6. 補足：本カタログ対象外のスキル（無効化中・特定プロジェクト専用）

- **無効化中のプラグイン（`~/.gemini/config/config.json` で `enabled: false`）**:
  - `vercel-plugin`（41 件）：Next.js / AI SDK / Vercel Deploy / Firewall / Sandbox / Storage などの Vercel 開発支援スキル群（`/plugin` で有効化可能）
  - `remotion-suite`：動画生成向けプラグイン（`enabled: false`）
- **特定プロジェクト専用スキル**:
  - `math-physics-sheet`（ワークスペース内 `Study_exam/.agents/skills/math-physics-sheet/SKILL.md`）
