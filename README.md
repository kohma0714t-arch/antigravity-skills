# Antigravity Skills Ecosystem

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Antigravity](https://img.shields.io/badge/Google-Antigravity-orange.svg)](https://deepmind.google/)

Google DeepMind の次世代AIエージェントコーディング環境 **Antigravity (AGY)** のための、包括的なスキル（Skills）エコシステムです。

モバイルアプリ（React Native / Expo）とフルスタックWebアプリ（Next.js / Node.js / Tailwind CSS）の双方において、**「AI特有の不自然さ・テンプレート感を排除した高品質な設計・UI」**と**「自律的な実装・テスト・自動修復ループ」**を実現します。

---

## ⚡ クイックインストール (Quick Install)

ワンコマンドで、お使いの環境（`~/.gemini/config/skills/`）へ全スキルを一括導入できます。

### Windows (PowerShell)
```powershell
irm https://raw.githubusercontent.com/kohma0714t-arch/antigravity-skills/main/install.ps1 | iex
```

### macOS / Linux (Bash)
```bash
curl -fsSL https://raw.githubusercontent.com/kohma0714t-arch/antigravity-skills/main/install.sh | bash
```

> **手動インストールの場合**:
> 1. 本リポジトリを `git clone` します。
> 2. `skills/` フォルダ配下の全ディレクトリを、グローバル設定ディレクトリ（Windows: `C:\Users\<ユーザー名>\.gemini\config\skills\`、macOS/Linux: `~/.gemini/config/skills/`）またはプロジェクトの `.agents/skills/` にコピーしてください。

---

## 🏛️ アーキテクチャ・依存関係図 (Architecture)

```mermaid
flowchart TB
    subgraph Web_Eco ["Webアプリ開発エコシステム"]
        DESIGN_MASTER["design-master<br/>(参考サイト解析・デザイン定義書/トークン策定)"]
        WEB_CREATE["web-create<br/>(フルスタックWeb開発を一気通貫実行)"]
        DESIGN_MASTER ==>|docs/design-spec.md<br/>& デザイントークン| WEB_CREATE
    end

    subgraph Mobile_Eco ["モバイルアプリ開発オーケストレーション (React Native / Expo)"]
        subgraph Knowledge_Base ["基盤・規約ナレッジ"]
            APP_CODING["app-coding<br/>(構成規約・技術選定)"]
            APP_DESIGN["app-design<br/>(デザイントークン・UIパターン)"]
        end

        LEAD["lead-app-architect<br/>(全体統括・タスク分解・進行管理)"]

        subgraph Pipeline ["専門ワーカーパイプライン"]
            TYPE["1. type-specialist<br/>(TypeScript型定義・Zod)"]
            LOGIC["2. logic-specialist<br/>(Zustand・Hooks・Service)"]
            UI["3. ui-specialist<br/>(Expo Router画面・コンポーネント)"]
            QA["4. qa-specialist<br/>(テスト生成・自動検証)"]
        end

        APP_CODING -.->|構成テンプレート・規約参照| LEAD
        APP_CODING -.->|コーディング基準・状態管理方針| LOGIC
        APP_DESIGN -.->|デザイントークン・テーマ提供| UI

        LEAD ==>|1. 型定義指示| TYPE
        TYPE ==>|成果物: types/*| LOGIC
        LEAD ==>|2. ロジック指示| LOGIC
        LOGIC ==>|成果物: hooks/*, stores/*, services/*| UI
        LEAD ==>|3. UI実装指示| UI
        UI ==>|成果物: app/*, components/*| QA
        LEAD ==>|4. テスト・検証指示| QA

        QA -.->|テスト失敗・バグ検出レポート| LEAD
        LEAD -.->|自己修復指示| TYPE
        LEAD -.->|自己修復指示| LOGIC
        LEAD -.->|自己修復指示| UI
    end

    subgraph Meta_Environment ["メタスキル"]
        SKILL_CREATOR["skill-creator<br/>(スキルの作成・改善・評価)"]
    end
```

---

## 📦 収録スキル一覧 (Skills Directory)

### A. モバイルアプリ開発（React Native / Expo）パイプライン
仕様書（`spec.md`）から品質保証（QA）まで、専門スキルが連携して自律開発を行うパイプラインです。

| スキル名 | 種別 | 概要・役割 |
| :--- | :--- | :--- |
| **`lead-app-architect`** | 司令塔 (Orchestrator) | 仕様書・ユースケースを解析し、依存関係順にタスク分解して各専門スキルへ順次指示を出す全体統括スキル。 |
| **`type-specialist`** | 専門ワーカー | 仕様書・ユースケースに基づき、TypeScript 型定義および Zod バリデーションスキーマを生成。 |
| **`logic-specialist`** | 専門ワーカー | 型定義を元に、Zustand ストア、カスタムフック、API サービス層、ビジネスロジックを実装。 |
| **`ui-specialist`** | 専門ワーカー | 型定義・フックおよびデザイントークンに基づき、Expo Router 画面と UI コンポーネントを実装。 |
| **`qa-specialist`** | 専門ワーカー / QA | Jest / React Native Testing Library によるテストコード生成・実行・カバレッジ検証・不具合差し戻しを担当。 |
| **`app-design`** | デザイン規約 | モバイル向け UI/UX デザイン方針、デザイントークン、テーマ、スタイルガイドの策定・提供。 |
| **`app-coding`** | 基盤・規約 | Expo / React Native プロジェクトの構成テンプレート、コーディング規約、技術選定ガイドラインを提供。 |

### B. Webアプリ開発エコシステム（脱AI感 & フルスタック）
実在するプロのWebサイトの美しさを取り入れ、高品質なWebアプリを迅速に立ち上げます。

| スキル名 | 種別 | 概要・役割 |
| :--- | :--- | :--- |
| **`design-master`** | デザイン仕様・トークン策定 | 参考Webサイト（URL・複数可）や画像、印象コンセプトを解析し、AI感を排除したデザイン定義書（`docs/design-spec.md`）および実装用デザイントークン（CSS変数・Tailwind設定）を生成。 |
| **`web-create`** | 統合ワークフロー | フルスタック Web アプリの要件・デザインヒアリング（`design-master` 連携）、環境構築、フルスタック実装、起動テスト・自動修正、ドキュメント生成を一気通貫で完結。 |

### C. メタスキル
| スキル名 | 種別 | 概要・役割 |
| :--- | :--- | :--- |
| **`skill-creator`** | メタスキル | スキル定義（`SKILL.md`）自体の新規作成、改善、Eval 評価、トリガー最適化を実施。 |

---

## 🚀 使い方 (Usage Examples)

### 1. Web アプリをプロ品質で構築する場合
チャット欄で以下のように入力するだけです：
```text
/web-create
```
エージェントが参考WebサイトのURLや与えたい印象をヒアリングし、`design-master` と連携して「デザイン定義書」を確定させた上で、Next.js / Node.js などのフルスタックアプリを自動実装・起動検証まで完結させます。

### 2. モバイルアプリを仕様書から全自動開発する場合
プロジェクト内に `spec.md`（機能仕様）と `usecases.md`（ユースケース）を配置し、以下のように依頼します：
```text
仕様書に基づいてアプリを開発してください
```
`lead-app-architect` が起動し、型定義 → ロジック → UI → テスト の順で専門ワーカーを自律的にディスパッチし、エラーがあれば自動修正ループを回して完成させます。

---

## 🛠️ スキルの編集とGitHubへの同期・反映 (For Maintainers)

ローカル環境（`~/.gemini/config/skills/` または本リポジトリ内の `skills/`）でスキルを修正・追加した際、以下の方法で簡単に差分を双方向同期してGitHubへ公開できます。

### 方法1: バッチファイルをダブルクリック（最も簡単）
リポジトリフォルダ内の **`publish.bat`** をダブルクリックして実行します。
- グローバル環境とリポジトリの最新ファイルを自動で双方向同期します。
- 差分があれば、コンソール上でコミットメッセージを入力（またはEnterでデフォルトメッセージ）するだけで、自動で `git commit` & `git push` が完了します。

### 方法2: PowerShell コマンドで実行
```powershell
# 対話形式で実行
.\publish.ps1

# メッセージを直接指定して一括プッシュ
.\publish.ps1 "Add new feature to design-master"
```

---

## 📄 ライセンス (License)

本プロジェクトは [MIT License](LICENSE) の下で公開されています。
商用・非商用問わず自由にご利用・カスタマイズいただけます。
