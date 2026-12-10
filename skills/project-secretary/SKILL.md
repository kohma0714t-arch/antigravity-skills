---
name: project-secretary
description: Summarize and record project progress, including recent file changes, git logs/diffs, and conversation contexts, in a business-like manner. Make sure to use this skill whenever the user types '/seacreter', 'seacreter', '/secretary', 'secretary', or asks to summarize the project, show what they did, update the project summary, or request a progress report.
---

# プロジェクト秘書 (Project Secretary)

このスキルは、プロジェクト内で行われた変更、Git履歴、対話コンテキストを整理・分析し、ビジネスライクかつ詳細にまとめた報告書 `project_summary.md` を作成・更新するためのガイドラインです。

## 概要

ユーザーが `/seacreter` またはそれに関連するコマンドを実行した際、本スキルを起動します。
本スキルは、以下のステップでプロジェクトの変更内容を抽出し、簡潔ながら細部まで正確に記述した `project_summary.md` を出力します。

## 動作フロー

1. **プロジェクト情報の収集 [→ Gate 1]**:
   - `project-secretary/scripts/summarize.py` スクリプトを実行して、Gitの変更履歴 (`git diff`、`git log`) および最近変更されたファイルのリストを取得してください。
     - コマンド例: `python project-secretary/scripts/summarize.py`
   - スクリプトが実行できない場合は、標準ツールを使用して以下の情報を集めてください。
     - `git status` および `git diff` による変更差分
     - 最近のコミット履歴
     - 直近で作成または更新されたファイル
   - これまでのチャット会話ログ（コンテキスト）から、主要な設計決定事項や変更の背景となった議論を要約します。

2. **報告書の作成・更新 [→ Gate 2]**:
   - ワークスペースのルート直下に **`project_summary.md`** というファイルを作成、または既存のものを更新します。
   - 内容はビジネスライクで、簡潔かつ詳細なトーンでまとめます。

3. **チャットでの報告**:
   - Gate 2 合格後、`project_summary.md` を作成または更新したことをユーザーにチャット上で報告します。
   - チャットでの返答は、詳細な記述を `project_summary.md` に譲り、簡潔な進捗概要（数行程度）と「`project_summary.md` を作成しました」という案内のみに留めてください。

## 出力テンプレート (`project_summary.md`)

`project_summary.md` は以下の構造で作成・更新してください：

```markdown
# プロジェクト進捗概要

最終更新日時: [YYYY-MM-DD HH:MM:SS]

## 1. 実施した主な作業と変更点
[このセクションには、何を変更したか、新しく作成したファイル、修正したバグなどを、ファイル名へのリンク [filename](file:///path/to/file) を含めて記述します。箇条書きを用い、何のために何を行ったかを詳細かつ簡潔に記載します]

- **[コンポーネント名 / 機能名]**:
  - `[NEW]` [ファイル名](file:///path/to/file): 行った変更の内容と目的。
  - `[MODIFY]` [ファイル名](file:///path/to/file): 修正箇所と変更意図。

## 2. Git コミット履歴
[直近のコミット履歴を箇条書きで掲載します]

## 3. 会話ログに基づく設計決定事項・背景
[チャットでの会話から、なぜその変更を行ったのかの背景や、決定した設計事項を記録します]

## 4. 未完了のタスク・次のステップ
[現時点で残っている課題や、次に着手すべき作業を整理します]
```

---

## 各工程の批判的評価＆ブラッシュアップループ

各工程（Gate 1: 収集データ＆会話設計決定抽出 / Gate 2: `project_summary.md` 完成品）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "project-secretary Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で事実再照合・リンク修正・要約改善を行い、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md`（または `project_summary.md` 末尾注記）に記録してください。
