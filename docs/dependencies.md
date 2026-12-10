# Antigravity Skills 依存関係リファレンス

更新日: 2026-12-10  
対象範囲: 現在有効な全 53 スキル（リポジトリ収録 28 スキル ＋ 公式 `notion` 12 スキル ＋ ビルトイン 13 スキル）

このドキュメントでは、各スキルが**「どのスキルと連携するか」「内部でどの専門サブエージェントを呼ぶか」「どの外部ツール・Python/Node パッケージ・MCP サーバーに依存するか」**を網羅的に整理しています。

---

## 1. 全体スキル連携マップ（スキル間依存関係）

```mermaid
flowchart TB
    subgraph App_Eco ["アプリ・Web・UI・マネタイズ系"]
        LAA["lead-app-architect<br/>(Expo/RN 司令塔)"]
        WC["web-create<br/>(フルスタックWeb 司令塔)"]
        FD["frontend-design<br/>(脱AI感UI設計)"]
        MON["monetization-strategist<br/>(マネタイズ戦略/UX設計)"]
        LAA -.->|Phase 1.5 条件付き| MON
        WC -.->|Step 1.5 条件付き| MON
        LAA -.->|デザイン指針| FD
        WC -.->|デザイン指針| FD
    end

    subgraph Game_Plan ["ゲーム企画・ストーリー・アート設計系"]
        GSA["game-spec-architect<br/>(ゲームMVP仕様策定)"]
        GPD["game-plan-director<br/>(企画・数値・進捗統括)"]
        GST["game-story-architect<br/>(物語・世界観共創)"]
        SAE["story-asset-extractor<br/>(ストーリー素材抽出)"]
        GAD["game-art-director<br/>(配色・UI・質感規約)"]

        GSA -.->|Step 3.5 条件付き| MON
        GPD -.->|Step 2.5 条件付き| MON
        GST -->|完了後自動連携| SAE
        SAE -->|素材リスト引継| GAD
        GSA -->|Step 4 引継| GAD
    end

    subgraph Game_Prod ["ゲーム素材・実装パイプライン (Godot / Web)"]
        G2A["game-2d-asset-crafter<br/>(2D素材・シート化)"]
        PSS["pixel-sprite-studio<br/>(Mono-Pixドット絵補正)"]
        C2A["character-2d-animator<br/>(4方向アニメ＆検証)"]
        T2M["topdown-2d-map-architect<br/>(マップ＆BFS検証)"]
        BAC["blender-asset-creator<br/>(Blender 3Dモデル)"]
        G2D["godot-2d-specialist<br/>(Godot 4.x 2D実装)"]
        G3D["godot-3d-specialist<br/>(Godot 4.x 3D実装)"]
        WGC["web-game-create<br/>(Phaser/Pixi 2D Web)"]
        W3G["web-3d-game-create<br/>(Three.js 3D Web)"]
        TGD["threejs-game-director<br/>(Three.js 高速試作/最適化)"]

        GAD -->|2Dデザイン規約| G2A
        G2A <-->|ドット絵補正補完| PSS
        G2A -->|基準素材| C2A
        G2A -->|タイル素材| T2M
        C2A -->|SpriteFrames| G2D
        T2M -->|TileMapLayer| G2D
        GAD -->|3Dトーン規約| BAC
        BAC -->|.blend + コリジョン| G3D
        GSA -->|Web 2D| WGC
        WGC -.->|Phase 1.5 条件付き| MON
        GPD -->|3D Web| TGD
        W3G <-->|本格設計 vs 高速最適化| TGD
    end

    subgraph Creative_Dev ["資料・動画・開発支援・Git・Notion"]
        PCS["paper-cobalt-slides<br/>(専用Reveal.js優先)"]
        RJP["revealjs-presenter<br/>(汎用Reveal.js)"]
        SVP["sim-video-pipeline<br/>(Godot 3D縦型動画)"]
        GRL["grill-me / grilling<br/>(仕様・計画壁打ち)"]
        GCP["git-commit-push<br/>(コミット＆プッシュ)"]
        SEC["project-secretary<br/>(進捗レポート要約)"]
        NOTION["notion プラグイン (12件)<br/>(Wiki/タスク/会議/仕様同期)"]
        AGY["AGY管理群<br/>(skill-creator / plugin / automation 等)"]

        PCS -.->|通常優先| RJP
        SVP -.->|Godot 3Dオフスクリーン描画| G3D
        GCP <-->|履歴確認・反映| SEC
        NOTION -.->|Notion仕様から実装| LAA
        NOTION -.->|Notion仕様から実装| WC
    end
```

---

## 2. オーケストレーター別・内部サブエージェント依存関係

各親スキルは単一プロンプトで完結させず、`references/*.md` に定義された専門サブエージェントを順番または並列でディスパッチします。

### 2.1 `lead-app-architect`（`plugins/app-dev-suite`）

| 順序 | サブエージェント名 | 定義ファイル (`references/`) | 起動条件 | 入力依存 | 主な出力成果物 |
|---|---|---|---|---|---|
| 1 | `monetization-specialist` | `monetization-specialist.md` | **条件付き**（収益化あり/提案希望） | `docs/spec.md`, `docs/usecases.md` | `docs/monetization.md` |
| 2 | `app-asset-specialist` | `app-asset-specialist.md` | 必須（Phase 3） | `docs/spec.md` | `src/constants/theme.ts`, `src/assets/asset-manifest.ts`, 画像群 |
| 3 | `type-specialist` | `type-specialist.md` | 必須（Phase 4） | `docs/spec.md`（+ `docs/monetization.md`） | `src/types/*`（Zod スキーマ＋TS型） |
| 4 | `logic-specialist` | `logic-specialist.md` | 必須（Phase 5） | `src/types/*`（+ `docs/monetization.md`） | `src/stores/*`, `src/hooks/*`, `src/services/*` |
| 5 | `ui-specialist` | `ui-specialist.md` | 必須（Phase 6） | `theme.ts`, `asset-manifest.ts`, `types/*`, `stores/*` | `app/*`, `src/components/*` |
| 6 | `qa-specialist` | `qa-specialist.md` | 必須（Phase 7） | 全ソースファイル | `tsc --noEmit` & Jest 検証結果（最大3回修復ループ） |
| Gate | Critical Reviewer (`research`) | `critical-review-rubric.md` | Gate 1〜5 毎 | 各工程成果物 | `docs/review-log.md`（85点+・Blocker 0 必須） |

### 2.2 `web-create`（`plugins/app-dev-suite`）

| 工程 | 専門仕様 / サブエージェント | 参照ファイル (`references/`) | 役割と依存 |
|---|---|---|---|
| Step 1.5 | `monetization-specialist`（条件付き） | `monetization-specialist.md` | `docs/spec.md` を基に Stripe/クォータ/特商法を含む `docs/monetization.md` を策定 |
| Step 2 | デザイン定義 | `design-master.md` | 脱 AI 感規約に基づく `docs/design-spec.md` と CSS/Tailwind トークン策定 |
| Step 3〜6 | 画像・Backend・Frontend・起動検証 | `SKILL.md` 内ワークフロー | `generate_image`、API/DB、フロントエンド実装、`npm run build` 自動修復 |
| Gate | Critical Reviewer (`research`) | `critical-review-rubric.md` | Gate 1〜4 で 85 点+ 評価 |

### 2.3 `web-game-create`（`plugins/game-creator-suite`）

| 順序 | サブエージェント名 | 定義ファイル (`references/`) | 起動条件 | 入力依存 | 主な出力成果物 |
|---|---|---|---|---|---|
| 1 | `game-monetization-specialist` | `game-monetization-specialist.md` | **条件付き**（Phase 1.5） | `docs/gdd.md` | `docs/monetization.md`（広告フック・頻度上限・決済） |
| 2 | `game-asset-specialist` | `game-asset-specialist.md` | 必須（Phase 3） | `docs/gdd.md` | `src/assets/asset-manifest.ts`, 生成画像 |
| 3 | `game-audio-specialist` | `game-audio-specialist.md` | 必須（Phase 3） | `docs/gdd.md`, `audio-synthesizer.md` | `src/audio/sound-manager.ts`（Web Audio API） |
| 4 | `game-logic-specialist` | `game-logic-specialist.md` | 必須（Phase 4） | `asset-manifest.ts`（+ `docs/monetization.md`） | `src/entities/*`, `src/systems/*`, `src/config/constants.ts` |
| 5 | `game-scene-specialist` | `game-scene-specialist.md` | 必須（Phase 5） | 全素材・音響・ロジック | `src/scenes/*`, HUD, `src/main.ts` |
| 6 | `game-qa-specialist` | `game-qa-specialist.md` | 必須（Phase 6） | 全ソース | `npm run build` & `tsc --noEmit` 検証（最大3回修復） |

### 2.4 `web-3d-game-create`（`plugins/game-creator-suite`）

| 順序 | サブエージェント名 | 定義ファイル (`references/`) | 外部/MCP 依存 | 主な出力成果物 |
|---|---|---|---|---|
| 1 | `game-3d-asset-specialist` | `game-3d-asset-specialist.md` | **Polyfork MCP** (`polyfork:search_assets` 等), `generate_image` | `src/assets/asset-manifest.ts`, 3Dモデル/テクスチャ |
| 2 | `game-3d-audio-specialist` | `game-3d-audio-specialist.md` | Web Audio API / PositionalAudio | `src/audio/sound-manager.ts` |
| 3 | `game-3d-logic-specialist` | `game-3d-logic-specialist.md` | `three`, `cannon-es` (または Rapier3D) | `PlayerController.ts`, `PhysicsWorld.ts`, `constants.ts` |
| 4 | `game-3d-scene-specialist` | `game-3d-scene-specialist.md` | Three.js レンダラー・ポストプロセス | 照明・影・カメラ・2DオーバーレイHUD・`src/main.ts` |
| 5 | `game-3d-qa-specialist` | `game-3d-qa-specialist.md` | Vite / `tsc --noEmit` | ビルド検証・ドローコール/リソース破棄確認 |

### 2.5 `game-spec-architect` / `game-plan-director` / `threejs-game-director`

- **`game-spec-architect`**（`game-creator-suite`）：
  - `spec-interviewer`, `spec-task-decomposer`, `spec-asset-analyzer`, および条件付き `spec-monetization-strategist`（`references/spec-monetization-strategist.md`）を使用。完了後は `game-art-director` -> `godot-2d-specialist` または `blender-asset-creator` + `godot-3d-specialist` へ引き継ぐ。
- **`game-plan-director`**（`webgame-creator-pack`）：
  - 同梱 `scripts/calc_balance.py` で `docs/balance.md` を算出し、収益化あり時は `monetization-economist`（`references/monetization-economist.md`）を起動。完了後は `threejs-game-director` または `pixel-sprite-studio` へ引き継ぐ。
- **`threejs-game-director`**（`webgame-creator-pack`）：
  - `references/gameplay-systems.md`, `graphics-shaders.md`, `performance-patterns.md` を参照し、Gameplay / Graphics / UI / Audio の専門サブエージェントを統括する。

---

## 3. 外部ツール・ランタイム・ライブラリ・MCP 依存マトリクス

スキルおよび同梱スクリプトの実行に必要な外部依存関係は以下の通りです。

### 3.1 Python 環境とパッケージ依存

| 依存パッケージ / ランタイム | 必要とするスキル | 用途・呼び出しスクリプト |
|---|---|---|
| **Python 3（標準ライブラリのみ）** | `project-secretary` | `scripts/summarize.py`（`subprocess`, `os`, `sys`, `datetime` で git 差分要約） |
| **Python 3（標準ライブラリのみ）** | `game-plan-director` | `scripts/calc_balance.py`（`json`, `math`, `argparse` で戦闘数値・TTK 計算） |
| **Python 3 + `Pillow` (`PIL`)** | `game-2d-asset-crafter` | `extract_segments.py`, `pack_spritesheet.py`, `validate_sprite_quality.py` |
| **Python 3 + `Pillow` (`PIL`)** | `character-2d-animator` | `render_anim_preview.py`, `validate_animation.py`, `export_godot_spriteframes.py` |
| **Python 3 + `Pillow` (`PIL`)** | `topdown-2d-map-architect` | `build_topdown_map.py`, `validate_map_design.py`, `validate_map_structure.py` |
| **Python 3 + `Pillow` (`PIL`)** | `pixel-sprite-studio` | `generate_sprite_sheet.py`, `monopix_cleanup.py`（Mono-Pix 補正） |
| **Python 3 + `PyYAML`** | `skill-creator` | `scripts/quick_validate.py`（フロントマター検証。`run_eval.py`, `run_loop.py` 等は標準ライブラリ＋外部 CLI 連携） |
| **Python 3 + `edge-tts`** | `sim-video-pipeline` | `scripts/tts_synthesizer.py`（AI ナレーション音声合成） |

### 3.2 外部アプリケーション / CLI ツール依存

| 外部ツール | 必要とするスキル | 用途 |
|---|---|---|
| **Godot 4.x（CLI）** | `godot-2d-specialist`, `godot-3d-specialist`, `sim-video-pipeline` | 2D/3D ゲーム開発＆CLI 自動検証、および `capture_runner.py` による確定論的オフスクリーン連番 PNG レンダリング |
| **Blender 5.2（`bpy`）** | `blender-asset-creator` | `asset_templates.py`, `rig_anim_templates.py` によるヘッドレス 3D モデリング・リギング・Godot コリジョン出力 |
| **FFmpeg** | `sim-video-pipeline` | `scripts/video_muxer.py` による映像＋音声＋BGM の多重トラック MP4 エンコード |
| **Node.js / npm / npx** | `lead-app-architect`, `web-create`, `web-game-create`, `web-3d-game-create`, `threejs-game-director` | `create-expo-app`, `create-next-app`, `create-vite`, `tsc --noEmit`, `npm run build`, Jest 実行 |
| **Git CLI** | `git-commit-push`, `project-secretary` | 差分確認・ステージング・コミット・プッシュ・ログ抽出 |
| **Reveal.js（CDN / HTML）** | `paper-cobalt-slides`, `revealjs-presenter` | 単一 HTML プレゼン資料のレンダリング（ブラウザで表示） |

### 3.3 MCP サーバー・プラットフォーム依存

| MCP / 外部サービス | 提供元・設定場所 | 必要とするスキル |
|---|---|---|
| **Polyfork MCP** (`https://polyfork.dev/mcp`) | `plugins/game-creator-suite/mcp_config.json` | `web-3d-game-create`（3D アセット検索・取得）および `game-creator-suite` 系 3D スキル |
| **Notion MCP** (`notion_notion`) | Antigravity マーケットプレイス公式 `notion` プラグイン（アカウント連携要） | `notion-*` スキル全 12 件（ページ・DB・コメント・カレンダー操作） |
| **Antigravity ビルトインツール群** | Antigravity IDE / AGY 実行環境 | `generate_image`（画像生成系スキル全般）、`run_workflow`（`run-workflow`）、`schedule`（`automation`）、`swarm`（`swarm_pane` / `swarm_monitor`）、ローカル Conversations HTTP+JSON API（`conversations`） |

---

## 4. ローカル環境の依存チェック手順（Windows PowerShell）

スキル群をフル活用する前に、以下のコマンドで外部ツール・Python パッケージの導入状況を確認できます。

```powershell
# 基本 CLI の確認
git --version
node --version
npm --version
python --version
ffmpeg -version | Select-Object -First 1

# Python 必須パッケージの一括導入（画像処理・YAML・音声合成）
python -m pip install pillow pyyaml edge-tts

# Godot / Blender のパス確認（導入済みの場合）
Get-Command godot, blender -ErrorAction SilentlyContinue | Select-Object Name, Source
```
