---
name: lead-app-architect
description: 仕様書（spec.md / usecases.md）の策定からプロジェクト初期化、5つの専門サブエージェント（app-asset-specialist, type-specialist, logic-specialist, ui-specialist, qa-specialist）および収益化あり時の条件付きマネタイズ専門エージェント（monetization-specialist）を統括・ディスパッチし、自律的に最高品質のExpo/React Nativeモバイルアプリを制作する親オーケストレータースキル。ユーザーが「/expo-app-create」「/app-create」「/lead-app-architect」「Expoでアプリを作りたい」「React Nativeでアプリを作りたい」「スマホアプリを作りたい」「本格的なモバイルアプリを開発したい」と指示した場合に必ずこのスキルを起動すること。
---

# Lead App Architect — モバイルアプリ制作 親オーケストレーター

このスキルは、**Expo (Expo Router v3/v4) + React Native + TypeScript** を主軸とし、本格的なモバイルアプリケーションをゼロから自律的かつ最高品質で構築するための**親オーケストレータースキル**です。

単一のAIに全作業を委ねるのではなく、**5つの専門サブエージェント**に開発工程を専門分割・委譲し、明快な構造化コンテキスト伝達（`<SUBAGENT_CONTEXT>`）と自律修復ループ（最大3回）によって、プレースホルダーを完全排除した、実際に動く高品質なモバイルアプリを完成させます。

---

## 専門サブエージェント編成と職能一覧

本スキルでは、各専門職の仕様書を内部の `references/` ディレクトリに管理しています。
親エージェントは各サブエージェントをディスパッチする際、対応する `references/<specialist-name>.md` を参照し、その内容および `<SUBAGENT_CONTEXT>` を `invoke_subagent` の `Prompt` に渡して起動します。

| 専門サブエージェント仕様 | 担当フェーズ | 主な職能と成果物 |
| :--- | :--- | :--- |
| **`references/monetization-specialist.md`** | マネタイズ戦略＆UX設計（条件付き：Phase 1.5） | 収益化あり／提案希望時のみ起動。IAP/サブスク（RevenueCat）・AdMob・ペイウォールUX・規約チェック・実装契約を定義した `docs/monetization.md` の策定 |
| **`references/app-asset-specialist.md`** | ビジュアル＆アセット | `generate_image` を駆使したアプリアイコン、スプラッシュ、画面イラスト、エンプティステート画像の先行自律生成と `asset-manifest.ts`, `theme.ts` の出力 |
| **`references/type-specialist.md`** | 型定義＆スキーマ | 仕様書に基づく TypeScript 型定義（エンティティ、APIレスポンス、UIステート）および Zod バリデーションスキーマ（`src/types/*`）の実装 |
| **`references/logic-specialist.md`** | 状態管理＆フック | Zustand による永続化ストア、TanStack Query v5 による非同期カスタムフック、API/ローカルストレージサービス層（`src/stores/*`, `src/hooks/*`）の実装 |
| **`references/ui-specialist.md`** | 画面＆UIコンポーネント | Expo Router Typed Routes 画面（`app/*`）、NativeWind v4 / StyleSheet を用いたUIパーツ、実画像アセット（`AppImages`）の完全結合とSafeArea/キーボード対応 |
| **`references/qa-specialist.md`** | テスト＆自律修復 | `npx tsc --noEmit` 型チェック、Jestテスト実行、エラー原因特定（ASSET/TYPE/LOGIC/UI）と自動修復ディスパッチ（最大3回ループ） |

---

## 開発パイプライン・ワークフロー

```mermaid
graph TD
    User([ユーザーの要望]) --> Lead[lead-app-architect]
    Lead --> Spec[Phase 1: 要件ヒアリング & docs/spec.md, usecases.md 策定]
    Spec -->|収益化あり / 提案希望| Mon[Phase 1.5: monetization-specialist<br/>docs/monetization.md 策定]
    Spec -->|マネタイズなし| G1{"Gate 1: 独立批判的評価<br/>(85点+ & Blocker 0 / 最大3回)"}
    Mon --> G1
    G1 -->|PASS| Init[Phase 2: プロジェクト初期化 create-expo-app]
    
    subgraph "Subagent Pipeline"
        Init --> Asset[Phase 3: app-asset-specialist<br/>画像生成・asset-manifest.ts]
        Asset --> G2{"Gate 2"}
        G2 -->|PASS| Type[Phase 4: type-specialist<br/>型・Zodスキーマ生成]
        Type --> Logic[Phase 5: logic-specialist<br/>ストア・カスタムフック実装]
        Logic --> G3{"Gate 3"}
        G3 -->|PASS| UI[Phase 6: ui-specialist<br/>Expo Router画面・NativeWind UI実装]
        UI --> QA[Phase 7: qa-specialist<br/>tsc型チェック & Jest検証]
        QA --> G4{"Gate 4"}
    end

    G4 -->|PASS| Done[Phase 8: README作成 & 実機プレビュー案内]
    Done --> G5{"Gate 5"}
    G4 -->|FAIL (最大3回)| Fix{エラー原因別 修復ディスパッチ}
    Fix -->|ASSET| Asset
    Fix -->|TYPE| Type
    Fix -->|LOGIC| Logic
    Fix -->|UI| UI
```

---

## 各フェーズの詳細手順

### Phase 1: 要件ヒアリング & 仕様書策定
1. ユーザーに対話形式でアプリの目的、主要機能、ターゲット層、デザインの好み、**マネタイズ方針（なし / あり / 提案希望）**をヒアリングする。
2. 仕様書およびユースケースを作成し、プロジェクト内に記録する：
   - `docs/spec.md`: アプリ概要、機能一覧、画面一覧、データ構造
   - `docs/usecases.md`: 主要ユースケースとユーザーの操作フロー
   - `docs/task-breakdown.md`: 開発進捗チェックリスト

### Phase 1.5: マネタイズ戦略・UX設計エージェントのディスパッチ（条件付き）
Phase 1 で収益化方針が **「あり」または「提案希望」** の場合のみ、Gate 1 の前に **`monetization-specialist`**（`references/monetization-specialist.md`）を起動する：
- `docs/spec.md` / `docs/usecases.md` を基に、収益モデル（IAP・サブスク・AdMob）、SKU・価格表、ペイウォール/広告 UX、ストア審査要件、下流エージェント向け抽象インターフェース契約をまとめた **`docs/monetization.md`** を策定する（コード実装は行わない）。
- 「マネタイズなし」の場合は本フェーズをスキップする。

### Phase 2: プロジェクト初期化
1. TypeScript ベースの Expo プロジェクトを非対話形式でセットアップする：
   ```bash
   npx -y create-expo-app@latest ./ --template blank-typescript
   ```
2. 必要なライブラリ（`expo-router`, `react-native-safe-area-context`, `zustand`, `@tanstack/react-query`, `nativewind` 等）を構成する。

### Phase 3: 画像アセット＆デザイン専門エージェントのディスパッチ
**`app-asset-specialist` を起動**:
- `generate_image` を用いて、アイコン（`icon.png`）、スプラッシュ（`splash.png`）、画面内イラスト、空状態イラストを先行生成。
- プレースホルダー（灰色の箱やダミーURL）を完全排除。
- `src/constants/theme.ts` および `src/assets/asset-manifest.ts`（`AppImages` エクスポート）を出力。

### Phase 4: 型定義専門エージェントのディスパッチ
**`type-specialist` を起動**:
- `docs/spec.md` に基づき、データ型、ナビゲーションパラメータ型、Zod バリデーションスキーマを `src/types/*` に実装。
- `docs/monetization.md` が存在する場合は同設計書に従い、エンタイトルメント型・商品SKU型・広告枠ID型（`src/types/monetization.ts` 等）を併せて生成する。

### Phase 5: ロジック・状態管理専門エージェントのディスパッチ
**`logic-specialist` を起動**:
- `src/types/` をインポートし、Zustand ストア（`src/stores/`）および TanStack Query / 独自カスタムフック（`src/hooks/`）、モック/API通信サービス（`src/services/`）を実装。
- `docs/monetization.md` が存在する場合は、エンタイトルメント管理ストアと本番SDK差し替え可能な課金/広告モックサービス層を実装する。

### Phase 6: UI・画面実装専門エージェントのディスパッチ
**`ui-specialist` を起動**:
- 型定義・ストア・フック、および `AppImages`（実画像アセット）を統合し、Expo Router の画面コンポーネント（`app/*`）および UI パーツ（`src/components/*`）を実装。
- SafeArea やキーボード回避、タップ時のマイクロインタラクションを組み込む。
- `docs/monetization.md` が存在する場合は、同設計書の UX 規定に沿ってペイウォールモーダル、設定画面の「購入を復元」導線、広告バナー/リワード導線を組み込む。

### Phase 7: QA・自律検証＆自動修復ループ
**`qa-specialist` を起動**:
1. `npx tsc --noEmit` および `npx jest --passWithNoTests` を実測実行。
2. エラーが発生した場合は原因カテゴリを特定：
   - `ASSET`: 画像パスやアセットマニフェストの参照不備 → `app-asset-specialist` へ修正指示
   - `TYPE`: 型不整合や未定義型 → `type-specialist` へ修正指示
   - `LOGIC`: ストアの未定義メソッドやフック呼び出しミス → `logic-specialist` へ修正指示
   - `UI`: JSX構文、コンポーネントのProps不備、スタイルエラー → `ui-specialist` へ修正指示
3. 該当サブエージェントへ修正指示を再ディスパッチ（最大3回ループ）。
4. 全て PASS したら完了判定。

### Phase 8: ドキュメント整備 & 実機プレビュー案内
1. プロジェクトルートに `README.md` を作成：
   - アプリ概要、機能一覧、画面構成
   - 起動手順（`npx expo start`）
   - 実機プレビュー方法（Expo Go による QR コード読み取り、または `w` キーでの Web プレビュー）
2. ユーザーへ完成を報告し、プレビューコマンドを案内する。

---

## 標準コンテキスト伝達フォーマット (`<SUBAGENT_CONTEXT>`)

各サブエージェントをディスパッチする際は、必ず以下のMarkdownブロックをプロンプト冒頭に付与してください：

```markdown
<SUBAGENT_CONTEXT>
- **対象アプリ名**: {アプリタイトル}
- **参照仕様書**: docs/spec.md & docs/usecases.md（存在時は docs/monetization.md も参照）
- **担当スペシャリスト**: {サブエージェント名}
- **前提条件・参照成果物**:
  - デザイントークン: src/constants/theme.ts
  - 画像アセット定義: src/assets/asset-manifest.ts
  - 型定義: src/types/
  - 状態管理・フック: src/stores/ & src/hooks/
- **実装対象ファイル一覧**:
  - {ファイルパス1}
  - {ファイルパス2}
- **品質規約**: 
  - プレースホルダーの完全禁止（AppImagesから直接インポート）
  - TypeScript Strict準拠（any型の使用禁止）
  - モバイルSafeArea・キーボード回避対応
</SUBAGENT_CONTEXT>
```

---

## 各工程の批判的評価＆ブラッシュアップループ

各ゲート（Gate 1: Phase 1 仕様書 / Gate 2: Phase 3 アセット＆テーマ / Gate 3: Phase 4〜5 型・ロジック / Gate 4: Phase 6〜7 UI＆QA / Gate 5: Phase 8 README）の完了時、作成者による自己採点は禁止し、必ず `invoke_subagent`（`TypeName: "research"`, `Role: "lead-app-architect Critical Reviewer"`）を毎回新規コンテキストで起動して批判的評価を行います。

- **合格基準**: 100点満点で **85点以上** かつ **致命的欠陥（Blocker）0件** かつ **全観点で配点の60%以上**。
- **改善ループ**: 不合格時は `Blocker → Major → Minor` の順で担当サブエージェントへ修正指示を出し、再評価（各ゲート **最大3回**）。3回未達時はスコア推移と未解消課題をまとめてユーザーへ相談します。
- **詳細ルーブリック・起動プロンプト・記録手順**: [`references/critical-review-rubric.md`](references/critical-review-rubric.md) を参照し、各ゲートの結果を `docs/review-log.md` に記録してください。
