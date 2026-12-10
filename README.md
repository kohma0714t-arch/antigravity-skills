# Antigravity Skills Ecosystem

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Antigravity](https://img.shields.io/badge/Google-Antigravity-orange.svg)](https://deepmind.google/)

Google Antigravity (AGY) 環境向けに整備された、個人開発・チーム開発用のスキル（Skills）およびプラグイン（Plugins）の統合リポジトリです（ブランチ: `skills_new_2026_12`）。

本リポジトリには、**自作・個人導入の単体スキル 11 件（`skills/`）＋ 自作プラグイン 3 種・計 17 スキル（`plugins/`）＝ 計 28 スキルの実体** を収録しています。さらに `docs/` 配下のドキュメントでは、併用している **公式 `notion` プラグイン（12 件）および Antigravity ビルトイン標準スキル（13 件）を含めた全有効 53 スキル** の依存関係・説明・使い方を網羅しています。

---

## 詳細ドキュメント一覧

- 全体カタログ（Markdown版・全53件）: [docs/skills_catalog.md](docs/skills_catalog.md)
- 全体カタログ（HTML検索UI版・単一完結ファイル）: [docs/skills_catalog.html](docs/skills_catalog.html)
- 依存関係詳細（スキル間・サブエージェント・外部ツール/MCP）: [docs/dependencies.md](docs/dependencies.md)
- リポジトリ刷新 設計記録書: [docs/design.md](docs/design.md)

---

## リポジトリ構成

```text
antigravity-skills/
├── .gitignore
├── LICENSE
├── README.md                      # 全体概要・依存関係図・インストール・使い方ガイド
├── install.ps1                    # Windows PowerShell 一括インストーラ
├── install.sh                     # macOS / Linux Bash 一括インストーラ
├── publish.bat                    # Windows 同期・公開ランチャー
├── publish.ps1                    # ローカル <-> リポジトリ同期 ＆ 安全プッシュツール
├── docs/
│   ├── design.md                  # リポジトリ構成と設計判断の記録
│   ├── dependencies.md            # スキル間・サブエージェント・外部ツール/MCP 依存リファレンス
│   ├── skills_catalog.md          # 全53スキル詳細カタログ（Markdown）
│   └── skills_catalog.html        # 全53スキル インタラクティブ検索カタログ（HTML）
├── skills/                        # ユーザー追加・単体スキル実体（11スキル）
│   ├── find-skills/
│   ├── frontend-design/
│   ├── git-commit-push/
│   ├── grill-me/
│   ├── grilling/
│   ├── monetization-strategist/
│   ├── paper-cobalt-slides/
│   ├── project-secretary/
│   ├── revealjs-presenter/
│   ├── sim-video-pipeline/
│   └── skill-creator/
└── plugins/                       # 自作プラグイン実体（3プラグイン・17スキル）
    ├── app-dev-suite/             # モバイル (Expo) ＆ フルスタック Web アプリ開発（2スキル）
    ├── game-creator-suite/        # 企画・物語・アート・2D/3D素材・Godot・Webゲーム（12スキル + MCP）
    └── webgame-creator-pack/      # 企画/数値バランス・ドット絵補正・Three.js最適化（3スキル）
```

---

## アーキテクチャと全体依存関係図

各領域の親オーケストレーターは、条件付きマネタイズ設計（`monetization-strategist`）やデザイン指針、専門サブエージェント、外部 CLI/MCP と連携して動作します。内部サブエージェント単位の詳細な依存関係は [docs/dependencies.md](docs/dependencies.md) を参照してください。

```mermaid
flowchart TB
    subgraph App_Web ["アプリ・Web 開発パイプライン (app-dev-suite + user)"]
        LAA["lead-app-architect<br/>(Expo / React Native 司令塔)"]
        WC["web-create<br/>(フルスタック Web 司令塔)"]
        FD["frontend-design<br/>(意図的UI・脱AI感ガイド)"]
        MON["monetization-strategist<br/>(戦略・価格・広告UX・規約)"]
        LAA -.->|Phase 1.5 条件付き| MON
        WC -.->|Step 1.5 条件付き| MON
        LAA -.->|デザイン基準| FD
        WC -.->|デザイン基準| FD
    end

    subgraph Game_Pipeline ["ゲーム企画 -> 素材 -> 実装パイプライン"]
        GSA["game-spec-architect (MVP仕様)"]
        GPD["game-plan-director (数値/進捗)"]
        GST["game-story-architect (物語)"] --> SAE["story-asset-extractor (素材抽出)"]
        GSA -.->|Step 3.5 条件付き| MON
        GPD -.->|Step 2.5 条件付き| MON
        GSA --> GAD["game-art-director (ビジュアル規約)"]
        SAE --> GAD
        GAD --> G2A["game-2d-asset-crafter (2D素材)"]
        GAD --> BAC["blender-asset-creator (Blender 3D)"]
        G2A <--> PSS["pixel-sprite-studio (ドット絵補正)"]
        G2A --> C2A["character-2d-animator"]
        G2A --> T2M["topdown-2d-map-architect"]
        C2A --> G2D["godot-2d-specialist (Godot 2D)"]
        T2M --> G2D
        BAC --> G3D["godot-3d-specialist (Godot 3D)"]
        GSA --> WGC["web-game-create (Phaser 2D)"]
        WGC -.->|Phase 1.5 条件付き| MON
        GPD --> TGD["threejs-game-director (Three.js)"]
        W3G["web-3d-game-create (Three.js + Polyfork)"] <--> TGD
    end

    subgraph Ops_Creative ["資料・動画・開発支援・Notion・AGY基盤"]
        PCS["paper-cobalt-slides (専用スライド優先)"] -.-> RJP["revealjs-presenter"]
        SVP["sim-video-pipeline (縦型3D動画)"] -.-> G3D
        GRL["grill-me / grilling (設計壁打ち)"]
        GCP["git-commit-push"] <--> SEC["project-secretary"]
        NOTION["notion 公式 (12スキル / MCP連携)"] -.-> LAA
        NOTION -.-> WC
        AGY["ビルトイン13種 + skill-creator + find-skills"]
    end
```

---

## クイックインストール (Quick Install)

`install.ps1` / `install.sh` を使うと、リポジトリ内の `skills/`（11 件）を `~/.gemini/config/skills/` へ、`plugins/`（3 種）を `~/.gemini/config/plugins/` へ一括配置できます。

### Windows (PowerShell)

```powershell
# ローカルに clone して導入する場合（推奨）
git clone -b skills_new_2026_12 https://github.com/kohma0714t-arch/antigravity-skills.git
cd antigravity-skills
.\install.ps1

# リモートから直接導入する場合
irm https://raw.githubusercontent.com/kohma0714t-arch/antigravity-skills/skills_new_2026_12/install.ps1 | iex
```

※ 特定プロジェクト内のみに単体スキルを入れる場合は `.\install.ps1 -Target workspace`（`./.agents/skills/` へ配置）を使用してください。

### macOS / Linux (Bash)

```bash
git clone -b skills_new_2026_12 https://github.com/kohma0714t-arch/antigravity-skills.git
cd antigravity-skills
bash ./install.sh
```

### インストール後のプラグイン有効化

`plugins/` に配置した 3 プラグイン（`app-dev-suite`, `game-creator-suite`, `webgame-creator-pack`）を Antigravity で有効にするには、チャットで `/plugin` を開くか、`~/.gemini/config/config.json` の `"plugins"` セクションに以下が設定されていることを確認してください。

```json
"plugins": {
  "app-dev-suite": { "enabled": true },
  "game-creator-suite": { "enabled": true },
  "webgame-creator-pack": { "enabled": true }
}
```

---

## 外部ツール・ランタイム・MCP 依存早見表

各スキルに同梱されている補助スクリプトや外部連携を動かすための依存一覧です（詳細は [docs/dependencies.md](docs/dependencies.md)）。

| 外部依存 | 対象スキル | 備考・導入方法 |
|---|---|---|
| **Python 3 + `Pillow`** | `game-2d-asset-crafter`, `character-2d-animator`, `topdown-2d-map-architect`, `pixel-sprite-studio` | `pip install pillow` |
| **Python 3 + `PyYAML`** | `skill-creator` | `pip install pyyaml` |
| **Python 3 + `edge-tts`** | `sim-video-pipeline` | `pip install edge-tts` |
| **Godot 4.x CLI** | `godot-2d-specialist`, `godot-3d-specialist`, `sim-video-pipeline` | `godot` コマンドを PATH へ登録 |
| **Blender 5.2 (`bpy`)** | `blender-asset-creator` | Blender 5.2 CLI 実行環境 |
| **FFmpeg** | `sim-video-pipeline` | `ffmpeg` コマンドを PATH へ登録 |
| **Node.js / npm / Vite** | `lead-app-architect`, `web-create`, `web-game-create`, `web-3d-game-create`, `threejs-game-director` | Node.js LTS + npm |
| **Git CLI** | `git-commit-push`, `project-secretary` | `git` コマンド |
| **Polyfork MCP** | `web-3d-game-create` (`game-creator-suite/mcp_config.json`) | `https://polyfork.dev/mcp` |
| **Notion MCP (`notion_notion`)** | `notion` 公式プラグイン 12 スキル | Antigravity マーケットプレイス導入＋認証 |

---

## 収録スキル・プラグイン概要

### 1. 単体スキル（`skills/` — 11 件）

| スキル名 | 主な役割 | 主なトリガー例 |
|---|---|---|
| `monetization-strategist` | アプリ/ゲームの課金・広告・Web決済・ゲーム内経済 UX 設計（`docs/monetization.md`） | `/monetize`, 「マネタイズを考えて」 |
| `frontend-design` | テンプレ感を排した意図的 UI/ビジュアル設計＆2段階ゲートレビュー | 「UIデザインを良くしたい」 |
| `paper-cobalt-slides` | ユーザー専用「Paper & Cobalt」Reveal.js 1HTML スライド生成（最優先） | 「スライドを作って」「いつものデザインで」 |
| `revealjs-presenter` | 汎用 Reveal.js HTML プレゼンテーション生成 | 「別テーマでRevealJSスライド作成」 |
| `sim-video-pipeline` | Godot 4.x 3D描画 ＋ edge-tts ＋ FFmpeg による縦型 3D シミュレーション動画生成 | `/sim-video`, 「時間加速動画を作成して」 |
| `grill-me` | 深いインタビュー形式で要件・アーキテクチャ・仕様を徹底明確化 | `/grill-me` |
| `grilling` | 計画・意思決定の前提や甘さを突くストレステスト壁打ち | `grill`, 「計画の穴を突いてほしい」 |
| `git-commit-push` | 変更解析・日本語 Conventional Commits 作成・承認確認・安全なプッシュ | `/git-push`, 「コミットとプッシュをして」 |
| `project-secretary` | ファイル変更・git ログ/diff・会話文脈からビジネス調の進捗報告を作成 | `/secretary`, `/seacreter` |
| `find-skills` | 目的に合うインストール可能な外部スキルの検索・紹介 | 「〇〇できるスキルを探して」 |
| `skill-creator` | スキル新規作成・改修・eval ベンチマーク・発火トリガー精度最適化 | 「新しいスキルを作りたい」 |

### 2. 自作プラグイン（`plugins/` — 3 プラグイン・17 スキル）

- **`app-dev-suite`（2 スキル）**:
  - `lead-app-architect`: Expo / React Native アプリを 5 専門＋条件付き `monetization-specialist` で自律制作（`/app-create`）
  - `web-create`: フルスタック Web アプリを仕様〜デザイン・画像・課金UX・実装・起動修復まで一貫構築（`/web-create`）
- **`game-creator-suite`（12 スキル）**:
  - 企画・物語・造形統括: `game-spec-architect`, `game-story-architect`, `story-asset-extractor`, `game-art-director`
  - 素材・アニメ・マップ: `game-2d-asset-crafter`, `character-2d-animator`, `topdown-2d-map-architect`, `blender-asset-creator`
  - 実装: `godot-2d-specialist`, `godot-3d-specialist`, `web-game-create`（Phaser 3 / Pixi.js）, `web-3d-game-create`（Three.js / Cannon-es + Polyfork MCP）
- **`webgame-creator-pack`（3 スキル）**:
  - `game-plan-director`（数値計算 `calc_balance.py` ＋ 条件付き経済設計）, `pixel-sprite-studio`（Mono-Pix 補正）, `threejs-game-director`（即時 3D 試作＋フレーム落ち 10 大パターン最適化）

### 3. 併用中の公式プラグイン ＆ ビルトイン（ドキュメント網羅・25 件）

- **公式 `notion` プラグイン（12 件）**: `notion-setup`, `notion-set-up-my-project`, `notion-spec-to-implementation`, `notion-build-my-engineering-wiki`, `notion-create-my-team-handbook`, `notion-database-designer`, `notion-knowledge-capture`, `notion-meeting-prep`, `notion-research-documentation`, `notion-weekly-project-digest`, `notion-plan-marketing-campaigns`, `notion-organize-my-semester`
- **Antigravity ビルトイン標準（13 件）**: `antigravity-guide`, `agy-customizations`, `plugin`, `mcp-app-development`, `migrate-agent-settings`, `migrate-workflows`, `generative_ui`, `automation`, `run-workflow`, `conversations`, `ui-plugin-navigation`, `swarm_pane`, `swarm_monitor`

---

## シーン別の使い方

1. **Expo モバイルアプリを作る**: `/app-create` または「Expoでアプリを作りたい」と伝える。Phase 1 で収益化方針を聞かれるので「あり」または「提案希望」と答えると `monetization-specialist` が `docs/monetization.md` を自動生成し、型・ストア・UI へ引き継がれます。
2. **フルスタック Web アプリを作る**: `/web-create` で起動。デザイン規約（`design-master`）と条件付き課金設計（Stripe/クォータ/特商法）を含めてビルド検証まで完了します。
3. **2D / 3D Web ゲームを作る**: 2D は `/game-create`（`web-game-create`）、3D は `/3d-game-create`（`web-3d-game-create`）または `/threejs-game`（`threejs-game-director`）を使用します。
4. **Godot 4.x ゲームを企画から作る**: `/game-spec`（または「ゲームのストーリーを考えたい」）から開始すると、仕様・物語 -> 素材抽出 -> アート規約 -> 2D/3D 素材・アニメ・マップ -> Godot 実装へ順次に引き継がれます。
5. **プレゼン資料・3D 動画を作る**: スライドは「スライドを作って」（`paper-cobalt-slides` が優先起動）、縦型 3D 動画は `/sim-video`（`sim-video-pipeline`）を使用します。
6. **仕様壁打ち・進捗まとめ・Git 反映**: 実装前の深掘りは `/grill-me`、進捗報告は `/secretary`、コミット＆プッシュは「GitHubにプッシュして」（`git-commit-push`）を使用します。

---

## 自分の環境変更をリポジトリへ同期・公開する

ローカルの `~/.gemini/config/skills/` および自作 3 プラグインの更新を本リポジトリへ同期して現在のブランチへプッシュする場合は、`publish.ps1`（または `publish.bat`）を使用できます。

```powershell
.\publish.ps1
```

## ライセンス

[MIT License](LICENSE)
