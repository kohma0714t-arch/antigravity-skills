# git-commit-push Skill

## 1. 概要
本スキルは、Git作業ツリーにおける差分の検知、Conventional Commits形式（日本語）に準拠したコミットメッセージの自動策定、ユーザー承認フロー、およびGitHubなどのリモートリポジトリへの安全なプッシュを統制するAntigravity用拡張スキルです。

全ドキュメント、メッセージ、生成されるコミット内容において、絵文字は一切使用しません。

---

## 2. システム依存関係図
本スキルが動作するために必要な環境、外部ツール、リポジトリ、ネットワーク認証の依存関係を以下に示します。

```mermaid
graph TD
    subgraph AntigravityEnvironment["Antigravity 実行環境"]
        User["ユーザー (指示・承認入力)"]
        AgyAgent["エージェント (Antigravity)"]
        SkillFile["SKILL.md / ワークフロー定義"]
        AgyAgent -->|ルール参照| SkillFile
        User <-->|対話・確認要求| AgyAgent
    end

    subgraph HostSystem["ホスト環境 (Windows / POSIX)"]
        GitCLI["Git CLI (git.exe)"]
        LocalRepo["Gitリポジトリ (.git)"]
        WorkTree["作業ディレクトリ (変更ソースコード)"]
        GitConfig["Git設定 (user.name, user.email, core.editor)"]
    end

    subgraph Authentication["認証機構"]
        SSHKey["SSH鍵認証 (~/.ssh/id_ed25519)"]
        GitCred["Git Credential Manager / gh auth"]
    end

    subgraph RemotePlatform["リモート環境"]
        GitHub["GitHub リポジトリ (origin)"]
        BranchProtection["ブランチ保護ルール (main/master)"]
    end

    AgyAgent -->|コマンド実行| GitCLI
    GitCLI --> GitConfig
    GitCLI --> LocalRepo
    GitCLI --> WorkTree
    GitCLI -->|push / fetch| GitHub
    GitHub --> BranchProtection
    GitCLI -.-> SSHKey
    GitCLI -.-> GitCred
```

---

## 3. ワークフロー処理フロー図
変更検知から事前確認、プッシュ完了までの詳細な実行フローです。

```mermaid
flowchart TD
    Trigger["トリガー (発話またはコマンド)"] --> CheckRepo["リポジトリ状態の検証"]
    CheckRepo --> HasChanges{"変更ファイルが存在するか?"}
    
    HasChanges -- "なし" --> AbortNoChanges["終了: 変更なしを報告"]
    HasChanges -- "あり" --> AnalyzeDiff["差分解析 (git diff)"]
    
    AnalyzeDiff --> BuildMessage["Conventional Commits形式のメッセージ案作成"]
    BuildMessage --> PresentUser["変更概要・メッセージ案をユーザーへ提示"]
    
    PresentUser --> UserConfirm{"ユーザーの承認"}
    UserConfirm -- "修正希望" --> ReviseMessage["メッセージ修正"] --> PresentUser
    UserConfirm -- "中止" --> AbortUser["処理中断"]
    UserConfirm -- "承認" --> StageFiles["変更ファイルのステージング (git add)"]
    
    StageFiles --> ExecCommit["コミット実行 (git commit)"]
    ExecCommit --> CheckBranch["現在ブランチの確認"]
    
    CheckBranch --> IsProtected{"main または master か?"}
    IsProtected -- "はい" --> WarnUser["警告: 本番ブランチ直接プッシュの確認"]
    WarnUser --> PushApproved{"プッシュ続行の承認"}
    PushApproved -- "拒否" --> KeepLocal["プッシュ中断 (コミットのみ保持)"]
    PushApproved -- "承認" --> CheckUpstream["上流ブランチ設定の確認"]
    IsProtected -- "いいえ" --> CheckUpstream
    
    CheckUpstream --> HasUpstream{"upstream設定済みか?"}
    HasUpstream -- "未設定" --> PushNew["git push -u origin <branch>"]
    HasUpstream -- "設定済み" --> PushExisting["git push"]
    
    PushNew --> PushResult{"プッシュ成否の判定"}
    PushExisting --> PushResult
    
    PushResult -- "成功" --> ReportSuccess["完了報告 (コミットID, ブランチ, 統計)"]
    PushResult -- "失敗" --> ReportError["エラー解析と解決策提示 (pull/rebase等)"]
```

---

## 4. ディレクトリ構成
本スキルの配置構成です。

```text
git-commit-push/
|-- SKILL.md     # スキル仕様・システムプロンプト指示
`-- README.md    # 依存関係図・フロー図・利用手引書（本ファイル）
```

---

## 5. 前提要件と動作環境
本スキルを正常に動作させるためには、以下の要件を満たしている必要があります。

1. **Gitのインストール**: ホスト環境の環境変数 `PATH` に `git` コマンドが通っていること。
2. **Gitユーザー設定**: `git config user.name` および `git config user.email` が設定されていること。
3. **リモート認証**: 対象のGitHubリポジトリに対してプッシュ権限を持つ認証（SSH鍵またはPersonal Access Token/Credential Manager）が確立されていること。
4. **対象ディレクトリ**: コマンド実行時のカレントディレクトリがGitリポジトリ（`.git` が存在する階層またはその配下）であること。

---

## 6. コミットメッセージ規約（Conventional Commits 日本語）
コミットメッセージは以下の形式で生成されます。

```text
<type>(<scope>): <subject>

[任意: 詳細な変更理由や箇条書きの変更内容]
```

### Type一覧
| Type | 用途 | 記述例 |
|---|---|---|
| feat | 新機能や新しい仕様の実装 | `feat: ユーザー認証機能の実装` |
| fix | 不具合・バグの修正 | `fix: ログイン画面のバリデーションエラーを修正` |
| docs | ドキュメントやREADMEの修正 | `docs: API仕様書の更新` |
| style | 動作に影響しないコードスタイルの修正 | `style: インデントと空白の調整` |
| refactor | 機能変更を伴わないコード整理・改善 | `refactor: 共通関数のモジュール化` |
| perf | パフォーマンスチューニング | `perf: 画像読み込みの遅延実行対応` |
| test | テストコードの追加・更新 | `test: 認証モジュールの単体テスト追加` |
| chore | ビルド設定や依存パッケージの更新 | `chore: package.jsonの依存関係更新` |

---

## 7. 安全仕様
1. **コミット前確認**: 自動的にコミットやプッシュを完了させるのではなく、対象ファイル一覧とコミットメッセージ案を必ず提示し、ユーザーの承認を得ます。
2. **保護ブランチ警告**: 作業ブランチが `main` または `master` の場合、直接プッシュによる事故を防ぐため、追加の明示的確認を要求します。
3. **上流ブランチの自動設定**: 新規作成されたローカルブランチであっても、上流追跡設定（`-u origin <branch>`）を自動補完してプッシュを実行します。

---

## 8. 使用方法とトリガーキーワード
ユーザーが以下のような発言を行った場合に自動的にトリガーされます。

- 「GitHubにプッシュして」
- 「コミットしてプッシュして」
- 「変更をコミットして」
- 「git pushして」
- 「/git-push」
- 「修正内容をリモートへ反映して」

