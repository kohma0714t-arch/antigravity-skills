# Antigravity Skills Ecosystem 刷新設計記録書 (`skills_new_2026_12`)

作成日: 2026-12-10  
対象リポジトリ: `https://github.com/kohma0714t-arch/antigravity-skills`  
対象ブランチ: `skills_new_2026_12`

---

## 1. 刷新の背景とヒアリングで確定した要件

従来の `main` ブランチは、`skills/` 配下に初期のアプリ／Web制作スキル 10 件のみをフラットに格納していた。その後の運用拡張により、現在の環境では独立スキル・自作プラグイン（複数専門サブエージェントと補助スクリプト同梱）・公式マーケットプレイスプラグイン・ビルトイン標準スキルが混在し、相互依存や外部ツール要件も増大したため、`skills_new_2026_12` ブランチにて構成とドキュメントを全面刷新する。

### 確定仕様

| 項目 | 決定内容 |
|---|---|
| **実体格納対象（28 スキル）** | ユーザー追加の単体スキル 11 件（`skills/`）＋ 自作プラグイン 3 種計 17 件（`plugins/`） |
| **ドキュメント網羅対象（53 スキル）** | 上記 28 スキルに加え、利用中のマーケットプレイス公式プラグイン `notion`（12 件）および Antigravity ビルトイン標準スキル（13 件）を含めた全有効 53 スキルの説明・使い方・依存関係を収録 |
| **ドキュメント構成** | `README.md`（全体像・Mermaid 依存関係図・外部依存・導入手順・シーン別使い方）＋ `docs/` 配下に `design.md`, `dependencies.md`, `skills_catalog.md`, `skills_catalog.html` を配置 |
| **スクリプト更新** | `install.ps1`, `install.sh`, `publish.ps1` を `skills/` + `plugins/` 両対応かつ `skills_new_2026_12` ブランチ対応へ更新 |
| **表記・承認ルール** | `git-commit-push` 規約に従い絵文字を一切排除し、検証完了後に変更一覧と日本語 Conventional Commits メッセージ案を提示してユーザー承認後にコミット・プッシュを実施 |

---

## 2. ディレクトリ構成設計

```text
antigravity-skills/
├── .gitignore
├── LICENSE
├── README.md                      # エコシステム総合ガイド（概要・依存図・導入・使い方）
├── install.ps1                    # Windows PowerShell 導入スクリプト（skills + plugins 対応）
├── install.sh                     # macOS / Linux Bash 導入スクリプト（skills + plugins 対応）
├── publish.bat                    # Windows 同期・公開ランチャー
├── publish.ps1                    # 双方向同期＆現在ブランチへの安全プッシュツール
├── docs/
│   ├── design.md                  # 本設計記録書
│   ├── dependencies.md            # スキル間・サブエージェント間・外部ツール/MCP 依存関係詳細
│   ├── skills_catalog.md          # 全 53 スキル詳細カタログ（Markdown版）
│   └── skills_catalog.html        # 全 53 スキル検索・フィルタ UI カタログ（単一完結HTML版）
├── skills/                        # ユーザー追加・単体スキル実体（11 スキル）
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
└── plugins/                       # 自作プラグイン実体（3 プラグイン・計 17 スキル）
    ├── app-dev-suite/             # lead-app-architect, web-create
    ├── game-creator-suite/        # ゲーム企画・素材・Godot・Web 2D/3D 計 12 スキル + mcp_config.json
    └── webgame-creator-pack/      # game-plan-director, pixel-sprite-studio, threejs-game-director
```

### 設計判断と補足

1. **公式・ビルトインスキルの実体をリポジトリへ同梱しない理由**:
   - `notion`（12 スキル）は Antigravity マーケットプレイス経由のインストール・認証管理対象であり、ローカルコピーを強制上書きすると更新管理と競合する。またビルトイン 13 スキルは Antigravity 本体付属である。よってリポジトリの実体格納は自作・個人管理の 28 スキルに限定し、ドキュメント（`README.md` / `docs/`）側で全 53 スキルを網羅する。
2. **`publish.ps1` のプラグイン同期ガード**:
   - ユーザーの `~/.gemini/config/plugins/` には `notion` や無効化中の `vercel-plugin` 等も同居しているため、`publish.ps1` では自作 3 プラグイン（`app-dev-suite`, `game-creator-suite`, `webgame-creator-pack`）のホワイトリスト同期のみを行い、公式プラグインの誤混入を防止する。
3. **キャッシュ・機密ファイルの除外**:
   - `.gitignore` およびコピー処理の両方で `__pycache__/`, `*.pyc`, `.env` を除外し、クリーンなリポジトリ状態を維持する。

---

## 3. カタログ情報設計の拡張（41 件 -> 53 件）

前回までの有効スキル 41 件に対し、新たに有効導入された `notion` プラグイン 12 件を「カテゴリ 6：Notion 連携・ドキュメント・プロジェクト管理」として追加し、以下の **7 カテゴリ・6 提供元・全 53 件** として整理する。

- **カテゴリ一覧（53 件）**:
  1. ゲーム企画・ストーリー・デザイン（5 件）
  2. ゲーム素材・アニメーション・マップ制作（5 件）
  3. ゲーム実装（Godot / Web 2D・3D）（5 件）
  4. アプリ・Web・UI・動画・プレゼン制作（7 件）
  5. 開発支援・壁打ち・収益設計・Git・進捗管理（7 件）
  6. Notion 連携・ドキュメント・プロジェクト管理（12 件）
  7. Antigravity 設定・拡張・プラグイン・Swarm管理（12 件）
- **対象外（ドキュメント末尾に補足として明記）**:
  - 無効化中プラグイン：`vercel-plugin`（41 件、`enabled: false`）、`remotion-suite`（`enabled: false`）
  - 特定ワークスペース限定スキル：`Study_exam/.agents/skills/math-physics-sheet`（1 件）
