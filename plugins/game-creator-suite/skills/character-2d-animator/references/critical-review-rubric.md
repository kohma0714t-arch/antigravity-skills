# Character 2D Animator — 各工程 批判的評価ルーブリック (Critical Review Rubric)

本ドキュメントは、`character-2d-animator` の各工程完了時にアニメーション仕様・連番コマ＆プレビューGIF・Godot `SpriteFrames` パッケージを**独立した批判的視点**で評価し、基準値に達するまでブラッシュアップを繰り返すための品質ゲート規約です。

---

## 1. 独立批判的レビュアーの原則 (Independent Critic Protocol)

- **自己採点の禁止**: コマ展開・GIF生成・`.tres` 出力を実行したエージェントは自身の成果物を合格判定してはならない。
- **独立コンテキスト起動**: 各 Gate 到達時、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "character-2d-animator Critical Reviewer"`）を**毎回新規コンテキストで起動**する。
- **エビデンス必須**: レビュアーは基準スプライト、連番PNG、プレビューGIF/フィルムストリップ、`validate_animation.py` 実測ログ、`.tres` ファイル、`references/animation_state_rules.md` / `godot_animated_sprite_guide.md` を直接確認し、具体的なフレーム番号や数値根拠で採点する。

---

## 2. 合格基準とループ制御 (Pass Criteria & Loop Control)

| 項目 | 基準・ルール |
| :--- | :--- |
| **合格条件 (`PASS`)** | 1. 総合スコア **85 / 100 点以上**<br>2. **致命的欠陥 (Blocker) が 0件**（1件でもあれば強制 `FAIL`）<br>3. **観点別足切り**: すべての観点で **配点の 60% 以上** を獲得 |
| **不合格時 (`FAIL`)** | `Blocker → Major → Minor` の順で問題のステート／フレームを補正・再生成し、`validate_animation.py` とプレビュー生成を再実行の上、独立レビュアーを**新規起動**して再採点する。 |
| **最大反復回数** | 各 Gate につき **最大3回ループ**（初回作成 → 評価1 → 改善1 → 評価2 → 改善2 → 評価3 → 改善3 → 最終評価）。 |
| **未達時のエスカレーション** | 3回未達時はループを停止し、セクション6の「エスカレーション・レポート」でユーザーに判断を仰ぐ。 |
| **設計・レビュー記録義務** | 各 Gate 通過後、ジッター・体積ブレ値とスコア推移を `docs/review-log.md` に記録する。 |

---

## 3. 工程別ルーブリック (Gate別 採点表 & Blocker条件)

### Gate 1: Step 1 完了後 — アニメーション仕様
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| 全ステート・4方向網羅 | 35 | 21 | 必須ステート（Idle/Walk/Dash/Attack/Hurt/Death）や4方向（down/up/left/right）の欠落 |
| FPS・コマ数・ループ妥当性 | 35 | 21 | ステートごとのFPS・ループ設定がゲームプレイ速度と不整合 |
| 基準スプライト規格整合 | 30 | 18 | `game-2d-asset-crafter` のセルサイズ・パレット・`animation_state_rules.md` との不整合 |
| **合計** | **100** | — | — |

- **Blocker条件**: 基準スプライトの欠如 / 必須ステートまたは方向定義の重大な抜け。

### Gate 2: Step 2〜3 完了後 — コマ展開＆品質テスト (`validate_animation.py` ログ・GIF)
※`scripts/validate_animation.py` の実測ログおよび `render_anim_preview.py` で出力したGIF/フィルムストリップを必須入力とする。
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| ジッター・体積ブレ定量合格 | 30 | 18 | 重心ブレ 3.5px 超過、シルエット面積変動 ±25% 超過、ループ接続異常 |
| モーション手触り（タメ・フォロースルー） | 30 | 18 | 棒立ち移動、攻撃のタメ/振り切り不足、左右/上下方向の区別不明瞭 |
| 衣装・頭身一貫性 | 25 | 15 | 特定フレームでの頭身変化、パーツ消失、向き反転時の非対称ミス |
| ループ滑らかさ | 15 | 9 | 最終フレームから1フレーム目へ戻る際のカクつき |
| **合計** | **100** | — | — |

- **Blocker条件**: `validate_animation.py` 不合格（ジッター > 3.5px または 体積ブレ > ±25%） / 別キャラ化したフレームの存在 / コマ見切れ。

### Gate 3: Step 5 完了後 — Godot `SpriteFrames` `.tres` パッケージ
※`scripts/export_godot_spriteframes.py` で生成された `.tres` ファイルと `references/godot_animated_sprite_guide.md` を必須入力とする。
| 観点 | 配点 | 足切り (60%) | 主な減点基準 |
| :--- | :---: | :---: | :--- |
| `.tres` 構文・アニメ名・ループ設定正確性 | 40 | 24 | Godot 4.x `SpriteFrames` 構文不備、ステート名不一致、Death/Hurt等のループ誤設定 |
| パス・依存整合 | 30 | 18 | 参照PNGパス誤り、`ext_resource` IDの不整合 |
| `godot-2d-specialist` 連携準備 | 30 | 18 | `CharacterBody2D` アタッチ用の規格・操作説明不足 |
| **合計** | **100** | — | — |

- **Blocker条件**: `.tres` の構文エラーまたは存在しないPNGパス参照 / 必須アニメーション名の欠落。

---

## 4. 独立レビュアー起動プロンプト雛形 (`invoke_subagent`)

```markdown
あなたは `character-2d-animator` の独立批判的レビュアー（Critical Reviewer）です。
2Dゲームアニメーション品質基準に基づき、以下の工程成果物を批判的に評価し、100点満点で採点してください。

- **対象ゲート**: {Gate 1 / Gate 2 / Gate 3}
- **ループ回数**: {1 / 2 / 3} 回目
- **評価対象ファイル**: {仕様メモ / 連番PNG / プレビューGIF / .tresファイル}
- **参照すべき仕様・規約**: references/animation_state_rules.md, references/godot_animated_sprite_guide.md, references/critical-review-rubric.md
- **スクリプト実行ログ**: {validate_animation.py / render_anim_preview.py / export_godot_spriteframes.py のログ}
- **前回指摘事項（2回目以降）**: {前回指摘リスト、初回は「なし」}

必須指示:
1. 画像・GIF・.tres・ログを直接 read_file 等で確認し、具体的なステート・方向・フレーム番号・数値を根拠に挙げよ。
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
| 観点 | 配点 | 足切り(60%) | 得点 | 足切り判定 | 具体的な減点根拠（ステート・方向・フレーム・ログ数値） |
| :--- | :---: | :---: | :---: | :---: | :--- |
| {観点1} | {X} | {Y} | {Z} | OK / NG | ... |

### Blocker（致命的欠陥：即修正必須）
- [ ] **[B-1]** {ステート/方向/フレーム}: {欠陥内容と修正方法}

### Major / Minor 改善指摘
- [ ] **[Major-1]** {箇所}: {改善提案}
- [ ] **[Minor-1]** {箇所}: {改善提案}

### 総評・次回確認事項
{前回指摘の解消確認と、`godot-2d-specialist` 連携上の注意点}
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
  1. 対象ステートまたはコマ数を絞って再展開する
  2. 基準スプライトのシルエット・パーツ構成を見直してからアニメを再生成する
  3. 現状のGIFをユーザーに提示し、手動ドット修正前提で `.tres` 出力へ進む
```
