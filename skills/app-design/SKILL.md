---
name: app-design
description: モバイルアプリのUI/UXデザインを作成・ブラッシュアップするスキル。ユーザーから参考デザイン（写真・スクリーンショット・文章による説明）を受け取り、React Native / Expo アプリ向けのデザインシステムとUIコンポーネントに落とし込む。ユーザーが「アプリのデザイン」「UI」「UX」「画面デザイン」「見た目」「レイアウト」「カラーパレット」「フォント」「アプリの雰囲気」「おしゃれなアプリ」「参考にしたいアプリ」「デザインを参考に」「こんな感じの画面」などに言及した場合は必ずこのスキルを使用すること。デザインモックアップの作成、デザイントークンの定義、スタイルガイドの策定もこのスキルで対応する。
---

# App Design — モバイルアプリ UI/UX デザイン

ユーザーの要望や参考イメージからモバイルアプリのデザインを作り上げるスキル。
デザインモックアップの生成、デザイントークンの定義、React Native用StyleSheet出力まで一貫して対応する。

## 基本原則

1. **ヒアリングファースト**: デザインに入る前に、ユーザーのビジョンを深く理解する
2. **視覚的コミュニケーション**: 文章だけでなく、モックアップ画像を生成して確認を取る
3. **一貫性**: デザイントークンで統一されたデザインシステムを構築する
4. **実装可能性**: 見た目だけでなく、React Native で実装できるデザインを提案する

---

## Phase 1: デザインヒアリング（必須）

デザインの方向性を決めるために、以下の情報を必ずユーザーから収集する。
ヒアリングは対話的に行い、ユーザーが答えやすいように選択肢を提示する。

### 参考デザインの収集

ユーザーから以下のいずれかの形式で参考情報を受け取る：

1. **参考画像・スクリーンショット**
   - 他のアプリの画面キャプチャ
   - Dribbble / Behance などのデザイン作品
   - 手書きのスケッチやワイヤーフレーム
   - Webサイトやアプリのスクリーンショット

2. **参考アプリ名**
   - 「Instagram みたいな感じ」「LINE のトーク画面みたいに」など
   - 具体的にどの部分が気に入っているのかを深掘りする

3. **文章による説明**
   - 雰囲気やトーン（「モダンで洗練された」「温かみのある」「ミニマル」など）
   - 色のイメージ（「青系でクール」「パステルで柔らかい」など）
   - ターゲットユーザーの好みや年齢層

### 必須ヒアリング項目

1. **ブランドイメージ / 世界観**
   - アプリが与えたい印象は？（プロフェッショナル、カジュアル、高級感、親しみやすさ）
   - 既存のブランドガイドラインはあるか？
   - ロゴやブランドカラーは決まっているか？

2. **デザインスタイルの方向性**
   以下から近いものを選んでもらう（複数可）：
   - **ミニマル**: 余白多め、シンプル、情報を絞る
   - **リッチ**: グラデーション、影、奥行き感
   - **フラット**: 平面的、カラフル、アイコン重視
   - **ニューモーフィズム**: 柔らかい凹凸、モダン
   - **グラスモーフィズム**: 透明感、ぼかし、重なり
   - **ダーク**: ダークモード基調、コントラスト強め
   - **オーガニック**: 丸み、自然な色、柔らかい印象

3. **カラーの好み**
   - 好きな色 / 使いたい色はあるか？
   - 避けたい色はあるか？
   - ダークモード対応は必要か？

4. **ターゲットユーザー**
   - 年齢層
   - テックリテラシーのレベル
   - 使用シーン（通勤中、仕事中、リラックス時など）

5. **参考にしたくない例**
   - こうはしたくない、という例があれば聞く（方向性の絞り込みに有効）

### ヒアリング時の心がけ

- 技術用語を避け、感覚的な言葉で質問する
- 「ニューモーフィズム」ではなく「ボタンが浮き出たような、ちょっと立体的な感じ」
- ユーザーが迷っている場合は、2-3パターンのモックアップを生成して選んでもらう
- 参考画像が提供された場合、画像のどこが気に入っているのか具体的に確認する
  - レイアウト？配色？フォント？アニメーション？全体の雰囲気？

---

## Phase 2: デザインシステムの構築

ヒアリング結果をもとに、まずデザインシステムの基盤を作る。

### デザイントークンの定義

以下の要素を定義し、`constants/design-tokens.ts` として出力する：

```typescript
// constants/design-tokens.ts

export const colors = {
  // プライマリカラー
  primary: {
    50: '#EEF2FF',
    100: '#E0E7FF',
    200: '#C7D2FE',
    300: '#A5B4FC',
    400: '#818CF8',
    500: '#6366F1',  // メイン
    600: '#4F46E5',
    700: '#4338CA',
    800: '#3730A3',
    900: '#312E81',
  },
  // セカンダリカラー
  secondary: { /* ... */ },
  // ニュートラル（グレースケール）
  neutral: { /* ... */ },
  // セマンティックカラー
  success: '#10B981',
  warning: '#F59E0B',
  error: '#EF4444',
  info: '#3B82F6',
  // 背景色
  background: {
    primary: '#FFFFFF',
    secondary: '#F9FAFB',
    tertiary: '#F3F4F6',
  },
  // テキストカラー
  text: {
    primary: '#111827',
    secondary: '#6B7280',
    tertiary: '#9CA3AF',
    inverse: '#FFFFFF',
  },
} as const;

export const typography = {
  fontFamily: {
    regular: 'Inter_400Regular',
    medium: 'Inter_500Medium',
    semiBold: 'Inter_600SemiBold',
    bold: 'Inter_700Bold',
  },
  fontSize: {
    xs: 12,
    sm: 14,
    base: 16,
    lg: 18,
    xl: 20,
    '2xl': 24,
    '3xl': 30,
    '4xl': 36,
  },
  lineHeight: {
    tight: 1.25,
    normal: 1.5,
    relaxed: 1.75,
  },
} as const;

export const spacing = {
  xs: 4,
  sm: 8,
  md: 12,
  lg: 16,
  xl: 20,
  '2xl': 24,
  '3xl': 32,
  '4xl': 40,
  '5xl': 48,
} as const;

export const borderRadius = {
  none: 0,
  sm: 4,
  md: 8,
  lg: 12,
  xl: 16,
  '2xl': 24,
  full: 9999,
} as const;

export const shadows = {
  sm: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.05,
    shadowRadius: 2,
    elevation: 1,
  },
  md: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.1,
    shadowRadius: 6,
    elevation: 3,
  },
  lg: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 10 },
    shadowOpacity: 0.15,
    shadowRadius: 15,
    elevation: 5,
  },
} as const;
```

### ダークモード対応

ダークモードが必要な場合は、ライト/ダーク両方のテーマを定義する：

```typescript
// constants/themes.ts
import { colors } from './design-tokens';

export const lightTheme = {
  background: colors.background.primary,
  surface: colors.background.secondary,
  text: colors.text.primary,
  textSecondary: colors.text.secondary,
  border: colors.neutral[200],
  // ...
};

export const darkTheme = {
  background: '#0F172A',
  surface: '#1E293B',
  text: '#F8FAFC',
  textSecondary: '#94A3B8',
  border: '#334155',
  // ...
};
```

---

## Phase 3: モックアップ生成とフィードバック

### モックアップの作成

`generate_image` ツールを使って、主要画面のモックアップを生成する。

モックアップ生成時のガイドライン：
- **iPhone のフレームなしで UI のみ**を描画する
- 画面ごとに個別の画像を生成する
- ユーザーの参考イメージの要素を取り入れる
- 現実的なダミーデータを使用する（「テスト」「サンプル」などは使わない）

### 主要画面のモックアップ対象

アプリの種類に応じて、以下の画面を優先的にモックアップする：

1. **スプラッシュ / オンボーディング画面**
2. **ホーム画面**（最も重要）
3. **詳細画面**
4. **プロフィール / 設定画面**
5. **入力フォーム画面**

### フィードバック収集

モックアップを1-2枚ずつ提示し、以下を確認する：
- 全体の印象は合っているか？
- 色味は好みか？
- レイアウトの構成はどうか？
- 変えたい部分はあるか？
- 追加したい要素はあるか？

ユーザーのフィードバックを受けて、デザインを修正・再生成する。
このサイクルを画面ごとに繰り返す。

---

## Phase 4: React Native コンポーネントへの変換

確定したデザインを React Native の StyleSheet として実装する。

### UI コンポーネントの出力形式

```tsx
// components/ui/Card.tsx
import { StyleSheet, View, ViewStyle } from 'react-native';
import { colors, borderRadius, shadows, spacing } from '@/constants/design-tokens';

type CardProps = {
  children: React.ReactNode;
  variant?: 'default' | 'outlined' | 'elevated';
  style?: ViewStyle;
};

export function Card({ children, variant = 'default', style }: CardProps) {
  return (
    <View style={[styles.base, styles[variant], style]}>
      {children}
    </View>
  );
}

const styles = StyleSheet.create({
  base: {
    borderRadius: borderRadius.lg,
    padding: spacing.lg,
    backgroundColor: colors.background.primary,
  },
  default: {
    borderWidth: 1,
    borderColor: colors.neutral[200],
  },
  outlined: {
    borderWidth: 2,
    borderColor: colors.primary[500],
    backgroundColor: 'transparent',
  },
  elevated: {
    ...shadows.md,
  },
});
```

### コンポーネントライブラリの構成

```
components/
├── ui/                     # 基本 UI コンポーネント
│   ├── Button.tsx          # ボタン（Primary, Secondary, Ghost, etc.）
│   ├── Card.tsx            # カード
│   ├── Input.tsx           # テキスト入力
│   ├── Avatar.tsx          # アバター
│   ├── Badge.tsx           # バッジ
│   ├── Chip.tsx            # チップ / タグ
│   ├── Divider.tsx         # 区切り線
│   ├── Icon.tsx            # アイコンラッパー
│   ├── Modal.tsx           # モーダル
│   ├── Skeleton.tsx        # ローディングスケルトン
│   └── Typography.tsx      # テキストスタイル（H1, H2, Body, Caption）
└── features/               # 機能固有コンポーネント
    └── (アプリに応じて作成)
```

---

## Phase 5: スタイルガイドの文書化

最終的なデザインの決定事項をスタイルガイドとしてまとめる。

### スタイルガイドの出力

`docs/style-guide.md` として以下を含むドキュメントを作成：

1. **カラーパレット**: すべての色とその用途
2. **タイポグラフィ**: フォント、サイズ、行間のルール
3. **スペーシング**: 余白・間隔のルール
4. **コンポーネント一覧**: 各コンポーネントの使用例とバリエーション
5. **アニメーション**: 使用するアニメーションの種類と持続時間
6. **アイコンスタイル**: 使用するアイコンセットとサイズルール
7. **ダークモード**: ライト/ダークテーマの切り替えルール

---

## デザインパターンの参考例

### よく使われるモバイルUIパターン

| パターン | 用途 | 実装のポイント |
|---------|------|--------------|
| カード型リスト | コンテンツ一覧 | 影と角丸で視覚的に分離 |
| ボトムシート | アクション選択 | react-native-bottom-sheet 推奨 |
| フローティングボタン | メインアクション | 右下固定、影を強めに |
| タブバー | 画面切り替え | アイコン + ラベル、選択状態を明確に |
| スケルトンローディング | 読み込み中 | コンテンツと同じ形でアニメーション |
| プルトゥリフレッシュ | データ更新 | アニメーション付きで直感的に |
| スワイプアクション | 項目操作 | 左右スワイプで異なるアクション |

### アニメーションのガイドライン

- **持続時間**: 200-400ms が自然に感じるレンジ
- **イージング**: Easing.bezier(0.25, 0.1, 0.25, 1) を基本とする
- **入場**: フェードイン + 下からスライド（translateY: 20 → 0）
- **退場**: フェードアウト + 上へスライド
- **タップフィードバック**: スケール変化（0.95 → 1.0）を 100ms で

---

## app-coding スキルとの連携

このスキルで作成したデザインシステムは、app-coding スキルのコーディングフェーズで直接使用される。
以下のファイルを app-coding スキルと共有する：

- `constants/design-tokens.ts` — カラー、タイポグラフィ、スペーシング等
- `constants/themes.ts` — ライト/ダークテーマ定義
- `components/ui/` — 基本 UI コンポーネント群
- `docs/style-guide.md` — デザインルールの文書

デザインの変更が発生した場合は、まずデザイントークンを更新し、コンポーネントに反映させる。
個別のコンポーネントで直接色やサイズを指定せず、必ずデザイントークンを参照する。
