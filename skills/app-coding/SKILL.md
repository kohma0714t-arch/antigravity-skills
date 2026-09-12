---
name: app-coding
description: Expo / React Native / TypeScript を用いた iOS アプリの新規作成・機能追加・デバッグ・EAS Build を支援するスキル。ユーザーが「アプリを作りたい」「モバイルアプリ」「iOS アプリ」「React Native」「Expo」「スマホアプリ」「iPhone アプリ」「ネイティブアプリ」などに言及した場合、または画面遷移・プッシュ通知・認証・API連携などモバイル固有の機能について尋ねた場合は、必ずこのスキルを使用すること。アプリのコーディングや実装に関する相談は、明示的に別技術を指定されない限りこのスキルで対応する。
---

# App Coding — Expo / React Native / TypeScript

iOS アプリを Expo + React Native + TypeScript で開発するための包括的なスキル。
新規プロジェクト作成からApp Store提出まで、コーディングに関するすべてのフェーズをカバーする。

## 基本原則

1. **ヒアリングファースト**: コードを書き始める前に、必ずユーザーの要件を深く理解する
2. **TypeScript 厳密モード**: `strict: true` を常に有効化し、型安全性を最大化する
3. **Expo Router**: ファイルベースルーティングを標準採用する
4. **段階的構築**: 小さく動くものを作り、ユーザーと確認しながら機能を積み上げる

---

## Phase 1: ヒアリング（必須）

コーディングに入る前に、以下の情報を必ずユーザーから収集する。
一度にすべてを聞くのではなく、会話の流れで自然に確認していく。

### 必須ヒアリング項目

1. **アプリの目的と概要**
   - 何を解決するアプリか？
   - ターゲットユーザーは誰か？
   - 一言で説明するとどんなアプリか？

2. **主要機能の洗い出し**
   - MVP（最小限の実用的な製品）として必要な機能は何か？
   - 将来追加したい機能はあるか？
   - 優先順位はどうか？

3. **画面構成**
   - どのような画面が必要か？
   - 画面間の遷移フローはどうか？
   - ナビゲーションパターン（タブ、スタック、ドロワーなど）はどれが適切か？

4. **データと外部連携**
   - バックエンド / API は何を使うか？（Firebase、Supabase、自前サーバーなど）
   - 認証は必要か？（メール、Google、Apple Sign-In など）
   - データの永続化はどうするか？

5. **対象プラットフォーム**
   - iOS のみか、Android も対象か？
   - 最低サポート OS バージョンは？

### ヒアリング時の心がけ

- ユーザーが技術に詳しくない場合は、専門用語を避けて分かりやすく質問する
- 「タブナビゲーション」ではなく「画面下にボタンが並んでいて切り替えられるやつ」のように伝える
- ユーザーが参考アプリを挙げた場合は、その特徴を一緒に分析する
- 決まっていない部分はベストプラクティスを提案し、ユーザーに選んでもらう

---

## Phase 2: プロジェクト設計

ヒアリング結果をもとに、コーディング前に設計を整理する。

### プロジェクト構成テンプレート

```
my-app/
├── app/                    # Expo Router（画面定義）
│   ├── (tabs)/             # タブナビゲーション
│   │   ├── _layout.tsx
│   │   ├── index.tsx       # ホーム
│   │   └── profile.tsx     # プロフィール
│   ├── _layout.tsx         # ルートレイアウト
│   ├── +not-found.tsx
│   └── modal.tsx
├── components/             # 再利用可能コンポーネント
│   ├── ui/                 # 汎用 UI パーツ
│   └── features/           # 機能固有コンポーネント
├── hooks/                  # カスタムフック
├── services/               # API・外部サービス連携
├── stores/                 # 状態管理（Zustand推奨）
├── types/                  # TypeScript 型定義
├── constants/              # 定数・設定値
├── utils/                  # ユーティリティ関数
├── assets/                 # 画像・フォント
├── app.json                # Expo 設定
├── tsconfig.json
└── package.json
```

### 技術選定ガイドライン

| カテゴリ | 推奨ライブラリ | 理由 |
|---------|--------------|------|
| ナビゲーション | Expo Router | ファイルベースで直感的、Expo公式 |
| 状態管理 | Zustand | 軽量・TypeScript親和性が高い |
| API通信 | TanStack Query + fetch | キャッシュ管理が強力 |
| フォーム | React Hook Form + Zod | バリデーションが型安全 |
| アニメーション | React Native Reanimated | ネイティブスレッドで60fps |
| スタイリング | StyleSheet + デザイントークン | パフォーマンスに優れる |
| ローカルストレージ | expo-secure-store / AsyncStorage | セキュアデータ / 一般データ |
| アイコン | @expo/vector-icons | Expo標準搭載 |

ユーザーの要件に応じて最適な選択をし、なぜその技術を選んだか説明する。

---

## Phase 3: コーディング

### プロジェクト新規作成

```bash
npx -y create-expo-app@latest ./ --template tabs
```

テンプレートが合わない場合は `blank-typescript` から始める:

```bash
npx -y create-expo-app@latest ./ --template blank-typescript
```

### コーディング規約

1. **コンポーネント**: 関数コンポーネント + TypeScript で記述
   ```tsx
   type Props = {
     title: string;
     onPress: () => void;
   };

   export function PrimaryButton({ title, onPress }: Props) {
     return (
       <Pressable onPress={onPress} style={styles.button}>
         <Text style={styles.text}>{title}</Text>
       </Pressable>
     );
   }
   ```

2. **ファイル命名**: コンポーネントは PascalCase、それ以外は camelCase
3. **インポート順序**: React → React Native → ライブラリ → ローカル
4. **エラーハンドリング**: try-catch を適切に使い、ユーザーに分かりやすいエラーメッセージを表示
5. **コメント**: 複雑なロジックには日本語コメントを付与

### 状態管理パターン

```tsx
// stores/useAuthStore.ts
import { create } from 'zustand';

type AuthState = {
  user: User | null;
  isLoading: boolean;
  signIn: (email: string, password: string) => Promise<void>;
  signOut: () => void;
};

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  isLoading: false,
  signIn: async (email, password) => {
    set({ isLoading: true });
    try {
      const user = await authService.signIn(email, password);
      set({ user, isLoading: false });
    } catch (error) {
      set({ isLoading: false });
      throw error;
    }
  },
  signOut: () => set({ user: null }),
}));
```

### よくある機能の実装パターン

スキル使用時、以下のパターンを参考にしつつ、ユーザーの要件に合わせてカスタマイズする：

- **認証フロー**: Expo Router の `(auth)` グループ + Protected Routes
- **リスト表示**: FlatList + TanStack Query の無限スクロール
- **フォーム**: React Hook Form + Zod スキーマバリデーション
- **画像アップロード**: expo-image-picker + presigned URL
- **プッシュ通知**: expo-notifications
- **ディープリンク**: Expo Router の linking 設定

---

## Phase 4: テスト・デバッグ

### 開発サーバー起動

```bash
npx expo start
```

### デバッグのアプローチ

1. **TypeScript エラー**: `npx tsc --noEmit` で型チェック
2. **ランタイムエラー**: Expo のエラーオーバーレイとコンソールログを確認
3. **レイアウト問題**: React Native DevTools の Inspector を使用
4. **パフォーマンス**: React DevTools の Profiler でレンダリング回数を確認

### テスト

```bash
# Jest でユニットテスト
npx jest

# 型チェック
npx tsc --noEmit

# Lint
npx eslint .
```

---

## Phase 5: ビルド・提出

### EAS Build セットアップ

```bash
# EAS CLI インストール
npm install -g eas-cli

# EAS 設定
eas build:configure

# iOS ビルド（開発用）
eas build --platform ios --profile development

# iOS ビルド（本番用）
eas build --platform ios --profile production
```

### App Store 提出

```bash
# App Store Connect へ提出
eas submit --platform ios
```

### app.json の必須設定

```json
{
  "expo": {
    "name": "アプリ名",
    "slug": "app-slug",
    "version": "1.0.0",
    "ios": {
      "bundleIdentifier": "com.example.myapp",
      "buildNumber": "1",
      "supportsTablet": false
    },
    "plugins": []
  }
}
```

---

## 実装中のコミュニケーション

- 各画面やコンポーネントを実装したら、その都度ユーザーに確認を取る
- 技術的な選択が必要な場面では、選択肢とそれぞれの利点を提示する
- エラーが発生した場合は、原因と修正方針を分かりやすく説明する
- ユーザーのフィードバックを積極的に求め、方向修正を恐れない

---

## app-design スキルとの連携

デザインに関する要件が出てきた場合は、app-design スキルを参照する。
app-design スキルで作成されたデザイントークンやスタイルガイドがある場合は、それに従ってコーディングする。
デザインファイル（カラーパレット、タイポグラフィ、スペーシングなど）は `constants/design-tokens.ts` として統合する。
