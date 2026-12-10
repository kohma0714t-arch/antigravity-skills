# Story Asset Extractor — 各工程 批判的評価ルーブリック (Critical Review Rubric)

本ドキュメントは、`story-asset-extractor` の各工程完了時に抽出アセット一覧および `assets_plan.md` マトリクスを**独立した批判的視点**で評価し、基準値に達するまでブラッシュアップを繰り返すための品質ゲート規約です。

---

## 1. 独立批判的レビュアーの原則 (Independent Critic Protocol)

- **自己採点の禁止**: 抽出作業者および内蔵サブエージェント（`asset-visual-extractor`, `asset-audio-extractor`, `asset-matrix-formatter`）は自身の成果物を合格判定してはならない。
- **独立コンテキスト起動**: 各 Gate 到達時、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "story-asset-extractor Critical Reviewer"`）を**毎回新規コンテキストで起動**する。
- **エビデンス必須**: レビュアーは `story.md`, `assets_plan.md`, `references/asset_matrix_template.md`, `references/asset_naming_conventions.md` を直接突き合わせ、抜け漏れ・命名違反・分類誤りを箇所単位で指摘する。

---

## 2. 合格基準とループ制御 (Pass Criteria & Loop Control)

| 項目 | 基準・ルール |
| :--- | :--- |
| **合格条件 (`PASS`)** | 1. 総合スコア **85 / 100 点以上**<br>2. **致命的欠陥 (Blocker) が 0件**（1件でもあれば強制 `FAIL`）<br>3. **観点別足切り**: すべての観点で **配点の 60% 以上** を獲得 |
| **不合格時 (`FAIL`)** | `Blocker → Major → Minor` の順で抽出漏れ補完・命名規則修正・マトリクス再構成を行い、独立レビュアーを**新規起動**して再採点する。 |
| **最大反復回数** | 各 Gate につき **最大3回ループ**（初回作成 → 評価1 → 改善1 → 評価2 → 改善2 → 評価3 → 改善3 → 最終評価）。 |
| **未達時のエスカレーション** | 3回未達時はループを停止し、セクション6の「エスカレーション・レポート」でユーザーに判断を仰ぐ。 |
| **設計・レビュー記録義務** | 各 Gate 通過後、スコア推移と補完したアセット項目を `docs/review-log.md`（または `assets_plan.md` 末尾）に記録する。 |

---

## 3. 工程別ルーブリック (Gate別 採点表 & Blocker条件)

### Gate 1: Step 1〜2 完了後 — 物語解析＆5大カテゴリー抽出
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| `story.md` 要素100%網羅 | 30 | 18 | ストーリー中の登場人物・ステージ・ギミック・重要アイテムの取りこぼし |
| 5大カテゴリー分類精度 | 25 | 15 | キャラ / 環境 / プロップ / 音響 / UI の誤分類や粒度不統一 |
| 暗黙必須アセット補完 | 25 | 15 | 物語に明記されない待機モーション、足音、UI枠、ポーズ/リザルト演出等の漏れ |
| 絵文字禁止・商用UI基準 | 20 | 12 | UIアセット案にUnicode絵文字前提の記述が混入している |
| **合計** | **100** | — | — |

- **Blocker条件**: 主要キャラ／ステージ／必須システム音・HUDのいずれかの欠落 / 絵文字UIの推奨混入。

### Gate 2: Step 3 完了後 — `assets_plan.md` マトリクス完成
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| 2D/3D仕様・命名規則準拠 | 30 | 18 | `references/asset_naming_conventions.md` 違反、`-col` や形式指定漏れ |
| MVP優先度妥当性 | 25 | 15 | ゲーム成立に必須な素材が「追加」扱い、逆に装飾が「MVP」過多 |
| 後続スキルマッピング正確性 | 25 | 15 | `game-art-director`, `blender-asset-creator`, `godot-2d/3d-specialist` への割当誤り |
| 重複・矛盾・欠落ゼロ | 20 | 12 | `asset_matrix_template.md` の列欠損、ID重複、ストーリーとの不整合 |
| **合計** | **100** | — | — |

- **Blocker条件**: `asset_naming_conventions.md` の重大違反 / 後続スキル割当不能 / テンプレート構造破損。

---

## 4. 独立レビュアー起動プロンプト雛形 (`invoke_subagent`)

```markdown
あなたは `story-asset-extractor` の独立批判的レビュアー（Critical Reviewer）です。
ゲームアセットPMとして、`story.md` との突合により抜け漏れや規約違反を徹底的に指摘し、100点満点で採点してください。

- **対象ゲート**: {Gate 1 / Gate 2}
- **ループ回数**: {1 / 2 / 3} 回目
- **評価対象ファイル**: {抽出メモ / assets_plan.md}
- **参照すべき仕様・規約**: story.md, references/asset_matrix_template.md, references/asset_naming_conventions.md, references/critical-review-rubric.md
- **前回指摘事項（2回目以降）**: {前回指摘リスト、初回は「なし」}

必須指示:
1. story.md と対象ファイルを直接突き合わせ、漏れ・重複・命名違反の具体箇所を根拠に挙げよ。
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
| 観点 | 配点 | 足切り(60%) | 得点 | 足切り判定 | 具体的な減点根拠（story.mdとの差分・行番号） |
| :--- | :---: | :---: | :---: | :---: | :--- |
| {観点1} | {X} | {Y} | {Z} | OK / NG | ... |

### Blocker（致命的欠陥：即修正必須）
- [ ] **[B-1]** {箇所}: {欠陥内容と修正方法}

### Major / Minor 改善指摘
- [ ] **[Major-1]** {箇所}: {改善提案}
- [ ] **[Minor-1]** {箇所}: {改善提案}

### 総評・次回確認事項
{前回指摘の解消確認と、後続制作スキルへの引継ぎ注意点}
```

---

## 6. 3回未達時エスカレーション・テンプレート

```markdown
### 品質ゲート未達エスカレーション — {Gate名}
最大3回のブラッシュアップループを実施しましたが、合格基準（85点以上・Blocker 0件・全観点60%以上）に達しませんでした。

- **スコア推移**: 1回目 `XX点` → 2回目 `YY点` → 3回目 `ZZ点`
- **解消済み事項**: {改善できた項目}
- **未解消の課題 / Blocker**: {残存課題と原因}
- **対応選択肢**:
  1. MVP対象アセット範囲を見直して再抽出する
  2. 制作次元（2D/3D）の方針を明確化してマトリクスを再生成する
  3. 現状の `assets_plan.md` をベースに不足分を補いながら次工程へ進む
```
