# Godot 3D Specialist — 各工程 批判的評価ルーブリック (Critical Review Rubric)

本ドキュメントは、`godot-3d-specialist` の各工程完了時に3Dシーン設計・実装コード・CLI自律検証結果を**独立した批判的視点**で評価し、基準値に達するまでブラッシュアップを繰り返すための品質ゲート規約です。

---

## 1. 独立批判的レビュアーの原則 (Independent Critic Protocol)

- **自己採点の禁止**: 親エージェントおよび実装サブエージェント（`3d-logic-specialist`, `3d-level-specialist`, `3d-ui-specialist`, `3d-vfx-audio-specialist`）は自身の成果物を合格判定してはならない。
- **独立コンテキスト起動**: 各 Gate 到達時、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "godot-3d-specialist Critical Reviewer"`）を**毎回新規コンテキストで起動**する。
- **エビデンス必須**: レビュアーは `.tscn`, `.gd`, `project.godot`, `.blend` 配置一覧、および `Godot --headless --quit` 実測ログを直接確認し、具体的なファイル名・行番号・ノードパスを根拠に採点する。

---

## 2. 合格基準とループ制御 (Pass Criteria & Loop Control)

| 項目 | 基準・ルール |
| :--- | :--- |
| **合格条件 (`PASS`)** | 1. 総合スコア **85 / 100 点以上**<br>2. **致命的欠陥 (Blocker) が 0件**（1件でもあれば強制 `FAIL`）<br>3. **観点別足切り**: すべての観点で **配点の 60% 以上** を獲得 |
| **不合格時 (`FAIL`)** | `Blocker → Major → Minor` の順で担当領域を修正し、Godot CLI 再検証を実施した上で、独立レビュアーを**新規起動**して再採点する。 |
| **最大反復回数** | 各 Gate につき **最大3回ループ**（初回作成 → 評価1 → 改善1 → 評価2 → 改善2 → 評価3 → 改善3 → 最終評価）。 |
| **未達時のエスカレーション** | 3回未達時はループを停止し、セクション6の「エスカレーション・レポート」でユーザーに判断を仰ぐ。 |
| **設計・レビュー記録義務** | 各 Gate 通過後、CLI検証結果・シーン/ライティング構成・スコア推移を `docs/review-log.md` に記録する。 |

---

## 3. 工程別ルーブリック (Gate別 採点表 & Blocker条件)

### Gate 1: Step 1 完了後 — 仕様・3Dシーン設計
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| 仕様＆アート規約整合 | 35 | 21 | `game-spec-architect` 仕様および `game-art-director`（3〜5色パレット・トーンマッピング）の反映漏れ |
| 3Dノード・Blender `.blend` 統合設計 | 35 | 21 | `CharacterBody3D`・`SpringArm3D`・`-col` インスタンス配置計画の不備 |
| 絵文字排除HUD・入力設計 | 30 | 18 | Unicode絵文字前提のUI、カメラ・移動入力マップの曖昧さ |
| **合計** | **100** | — | — |

- **Blocker条件**: 絵文字UIの採用 / Blenderアセットの配置計画欠如 / Forward Plus/D3D12 等の描画・ノード構成破綻。

### Gate 2: Step 2 完了後 — 3D実装レビュー (`.tscn`, `.gd`)
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| 3D操作感・`SpringArm3D` カメラ・ステートマシン | 30 | 18 | カメラ壁めり込み、`3d_state_machine.gd` 不整合、重力/ジャンプ挙動不良 |
| ライティング・影・WorldEnvironment品質 | 25 | 15 | `DirectionalLight3D` 影無効、環境光・トーンマッピング欠如による平板化 |
| コリジョン・Blenderアセット統合 | 25 | 15 | `.blend` モデルの `-col` 漏れ・すり抜け・スケール破綻 |
| GDScript型安全・UI/音響完成度 | 20 | 12 | 静的型抜け、絵文字HUD混入、`3d_audio_vfx_manager.gd` / `GPUParticles3D` 未統合 |
| **合計** | **100** | — | — |

- **Blocker条件**: 絵文字UIの使用 / コリジョン欠落による落下・すり抜け / 未定義ノード・リソース参照エラー。

### Gate 3: Step 3 完了後 — CLI自律検証 (`Godot --headless --quit`)＆最終QA
※`Godot_v4.7.2-stable_win64_console.exe --headless --quit` の実測ログを必須入力とする。
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| Exit code 0・インポート漏れ/エラー完全ゼロ | 40 | 24 | `.blend` インポート失敗、GDScriptパースエラー、未解消エラーログ |
| 全コアループ・勝敗動作担保 | 35 | 21 | タイトル/開始〜3Dアクション〜クリア/リトライ導線の欠陥 |
| 起動・調整ガイド明確性 | 25 | 15 | F5実機確認手順、カメラ/物理調整パラメータ案内不足 |
| **合計** | **100** | — | — |

- **Blocker条件**: Godot CLI Exit code ≠ 0 / インポート失敗または SCRIPT ERROR の残存 / メインシーン未設定。

---

## 4. 独立レビュアー起動プロンプト雛形 (`invoke_subagent`)

```markdown
あなたは `godot-3d-specialist` の独立批判的レビュアー（Critical Reviewer）です。
Godot 4.x 3Dゲーム品質基準に基づき、以下の工程成果物を批判的に評価し、100点満点で採点してください。

- **対象ゲート**: {Gate 1 / Gate 2 / Gate 3}
- **ループ回数**: {1 / 2 / 3} 回目
- **評価対象ファイル**: {project.godot, scenes/*.tscn, scripts/*.gd, assets/models/*}
- **参照すべき仕様・規約**: references/3d_state_machine.gd, references/3d_audio_vfx_manager.gd, references/critical-review-rubric.md
- **Godot CLI 検証ログ**: {Godot_v4.7.2-stable_win64_console.exe --headless --quit のログ}
- **前回指摘事項（2回目以降）**: {前回指摘リスト、初回は「なし」}

必須指示:
1. .tscn / .gd / CLIログを直接 read_file 等で確認し、ファイル・行番号・ノード設定を根拠に挙げよ。
2. references/critical-review-rubric.md の配点・60%足切り・Blocker条件に従い採点せよ。
3. 出力は同ファイルのセクション5「必須出力フォーマット」を厳守せよ。
```

---

## 5. 必須出力フォーマット (Critical Review Report Schema)

```markdown
## Critical Review Report — {Gate名} (Iteration {N}/3)
- **判定**: `PASS` / `FAIL`
- **総合スコア**: `XX / 100`（合格基準: 85以上）
- **Blocker件数**: `X` 件（合格基準: 0件）

### 観点別採点表
| 観点 | 配点 | 足切り(60%) | 得点 | 足切り判定 | 具体的な減点根拠（ファイル・行・ノード・ログ） |
| :--- | :---: | :---: | :---: | :---: | :--- |
| {観点1} | {X} | {Y} | {Z} | OK / NG | ... |

### Blocker（致命的欠陥：即修正必須）
- [ ] **[B-1]** {ファイル:行}: {欠陥内容と修正方法}

### Major / Minor 改善指摘
- [ ] **[Major-1]** {ファイル:行}: {改善提案}
- [ ] **[Minor-1]** {ファイル:行}: {改善提案}

### 総評・次回確認事項
{前回指摘の解消確認、3D描画・物理・F5実機確認上の注目ポイント}
```

---

## 6. 3回未達時エスカレーション・テンプレート

```markdown
### 品質ゲート未達エスカレーション — {Gate名}
最大3回のブラッシュアップループを実施しましたが、合格基準（85点以上・Blocker 0件・全観点60%以上）に達しませんでした。

- **スコア推移**: 1回目 `XX点` → 2回目 `YY点` → 3回目 `ZZ点`
- **解消済み事項**: {改善できた項目}
- **未解消の課題 / Blocker**: {残存課題とエラーログ}
- **対応選択肢**:
  1. `.blend` インポート構成（またはプリミティブ代替）を見直して再検証する
  2. カメラ/ステートマシンをシンプル化して安定動作を優先する
  3. 現状版を受領し、Godotエディタでの手動調整を前提に引き継ぐ
```
