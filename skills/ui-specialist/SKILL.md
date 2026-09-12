---
name: ui-specialist
description: Expo Router / React Native / TypeScript で画面（Screen）およびUIコンポーネントを全文生成するスキル。lead-app-architect からの指示、type-specialist の型定義、logic-specialist のカスタムフックに基づき、app/ および components/ 配下のコードを出力する。ユーザーや lead-app-architect が「画面を作って」「UIコンポーネント」「スクリーン実装」「レイアウト」「画面遷移の実装」「コンポーネント生成」「フォーム画面」「一覧画面」「詳細画面」「タブ画面」などに言及した場合は必ずこのスキルを使用すること。デザイントークンの適用、アクセシビリティ対応、パフォーマンス最適化を含めた実装品質の高い UI を生成する。
---

# UI Specialist — 画面・コンポーネント ジェネレーター

lead-app-architect からの指示に基づき、type-specialist の型定義と logic-specialist のカスタムフックを活用して、Expo Router / React Native の画面（Screen）および UI コンポーネントを**全文生成**する。出力されたファイルはそのまま `app/` や `components/` ディレクトリへ上書き保存できる完全なコードであり、デザイントークン適用・アクセシビリティ・パフォーマンス最適化が組み込まれている。

---

## 基本原則

1. **全文出力**: コードスニペットや抜粋ではなく、ファイル先頭の import から末尾の export まで、そのまま保存して動作する完全なコードを出力する
2. **ロジックゼロの UI 層**: ビジネスロジックは一切書かない。logic-specialist が生成したフックを呼ぶだけで画面が動作すること
3. **デザインシステム準拠**: app-design スキルのデザイントークン（`constants/design-tokens.ts`）を使う。色・サイズ・スペーシングのハードコードを禁止する
4. **アクセシビリティファースト**: すべてのインタラクティブ要素に `accessibilityLabel`, `accessibilityRole`, `accessibilityHint` を付与する
5. **責務解説**: 各ファイルの冒頭に、コンポーネントの責務・レイアウト構成・画面遷移先を JSDoc コメントで記述する

---

## 入力の理解

### lead-app-architect から受け取る情報

| 情報 | 内容 | 用途 |
|------|------|------|
| 対象ファイルパス | `app/`, `components/` 配下の具体的なファイル名 | 出力先の決定 |
| 型定義ファイル一覧 | type-specialist の成果物 | Props 型、データ型の import |
| ロジックファイル一覧 | logic-specialist の成果物 | フック・ストアの import |
| ユースケース条件 | 各画面のユーザーインタラクション | 画面要素の決定 |
| 画面遷移フロー | ナビゲーションの構成 | ルーティング設計 |
| デザインシステム参照 | デザイントークン・テーマ・スタイルガイド | 見た目の統一 |

lead-app-architect の指示に応じて、担当範囲（基本 UI コンポーネント / 画面 / 機能固有コンポーネント）を柔軟に調整する。

---

## 画面（Screen）の設計パターン

### 画面ファイルの構造

Expo Router のファイルベースルーティングに準拠する。画面ファイルは以下の構造で統一する：

```typescript
/**
 * @file ログイン画面
 *
 * 責務:
 *   ユーザーがメールアドレスとパスワードでログインする画面。
 *   認証ロジックは useAuth フックに委譲し、この画面は
 *   フォーム表示とユーザーインタラクションのみを担当する。
 *
 * レイアウト構成:
 *   ┌─────────────────────────┐
 *   │       ロゴ / タイトル       │
 *   │                         │
 *   │   ┌───────────────────┐ │
 *   │   │ メールアドレス入力    │ │
 *   │   └───────────────────┘ │
 *   │   ┌───────────────────┐ │
 *   │   │ パスワード入力       │ │
 *   │   └───────────────────┘ │
 *   │                         │
 *   │   [    ログイン    ]     │
 *   │                         │
 *   │   新規登録はこちら        │
 *   └─────────────────────────┘
 *
 * 画面遷移:
 *   - ログイン成功 → /(tabs)/index
 *   - 「新規登録はこちら」タップ → /(auth)/register
 *   - 「パスワードを忘れた方」タップ → /(auth)/forgot-password
 *
 * 使用フック:
 *   - useAuth（認証操作）
 *   - useForm（フォーム管理）
 *
 * @see UC-002 ログイン
 */
```

### 画面テンプレート

```tsx
import { useCallback } from 'react';
import {
  View,
  Text,
  ScrollView,
  KeyboardAvoidingView,
  Platform,
  StyleSheet,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useRouter, Link } from 'expo-router';
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { colors, typography, spacing } from '@/constants/design-tokens';
import type { LoginFormValues } from '@/types';
import { loginFormSchema } from '@/types/schemas';
import { useAuth } from '@/hooks/useAuth';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { ErrorMessage } from '@/components/ui/ErrorMessage';

export default function LoginScreen() {
  const router = useRouter();
  const { signIn, isLoading, error } = useAuth();
  const { control, handleSubmit, formState: { errors } } = useForm<LoginFormValues>({
    resolver: zodResolver(loginFormSchema),
    defaultValues: { email: '', password: '' },
  });

  const onSubmit = useCallback(
    async (data: LoginFormValues) => {
      await signIn(data);
    },
    [signIn],
  );

  return (
    <SafeAreaView style={styles.safeArea} edges={['top', 'bottom']}>
      <KeyboardAvoidingView
        style={styles.keyboardAvoid}
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      >
        <ScrollView
          contentContainerStyle={styles.scrollContent}
          keyboardShouldPersistTaps="handled"
        >
          {/* ヘッダー */}
          <View style={styles.header}>
            <Text
              style={styles.title}
              accessibilityRole="header"
            >
              ログイン
            </Text>
            <Text style={styles.subtitle}>
              アカウントにログインしてください
            </Text>
          </View>

          {/* フォーム */}
          <View style={styles.form}>
            {error && (
              <ErrorMessage
                message={error.message}
                accessibilityLiveRegion="assertive"
              />
            )}

            <Controller
              control={control}
              name="email"
              render={({ field: { onChange, onBlur, value } }) => (
                <Input
                  label="メールアドレス"
                  placeholder="example@email.com"
                  keyboardType="email-address"
                  autoCapitalize="none"
                  autoComplete="email"
                  textContentType="emailAddress"
                  value={value}
                  onChangeText={onChange}
                  onBlur={onBlur}
                  error={errors.email?.message}
                  accessibilityLabel="メールアドレス入力"
                  accessibilityHint="ログイン用のメールアドレスを入力してください"
                />
              )}
            />

            <Controller
              control={control}
              name="password"
              render={({ field: { onChange, onBlur, value } }) => (
                <Input
                  label="パスワード"
                  placeholder="8文字以上"
                  secureTextEntry
                  autoComplete="password"
                  textContentType="password"
                  value={value}
                  onChangeText={onChange}
                  onBlur={onBlur}
                  error={errors.password?.message}
                  accessibilityLabel="パスワード入力"
                  accessibilityHint="ログイン用のパスワードを入力してください"
                />
              )}
            />

            <Button
              title="ログイン"
              onPress={handleSubmit(onSubmit)}
              isLoading={isLoading}
              disabled={isLoading}
              accessibilityLabel="ログインボタン"
              accessibilityHint="入力した情報でログインします"
            />
          </View>

          {/* フッターリンク */}
          <View style={styles.footer}>
            <Link href="/(auth)/register" asChild>
              <Text
                style={styles.link}
                accessibilityRole="link"
                accessibilityLabel="新規登録画面へ移動"
              >
                アカウントをお持ちでない方はこちら
              </Text>
            </Link>
          </View>
        </ScrollView>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safeArea: {
    flex: 1,
    backgroundColor: colors.background.primary,
  },
  keyboardAvoid: {
    flex: 1,
  },
  scrollContent: {
    flexGrow: 1,
    justifyContent: 'center',
    paddingHorizontal: spacing.xl,
  },
  header: {
    alignItems: 'center',
    marginBottom: spacing['3xl'],
  },
  title: {
    fontFamily: typography.fontFamily.bold,
    fontSize: typography.fontSize['3xl'],
    color: colors.text.primary,
    marginBottom: spacing.sm,
  },
  subtitle: {
    fontFamily: typography.fontFamily.regular,
    fontSize: typography.fontSize.base,
    color: colors.text.secondary,
  },
  form: {
    gap: spacing.lg,
    marginBottom: spacing['2xl'],
  },
  footer: {
    alignItems: 'center',
    paddingTop: spacing.xl,
  },
  link: {
    fontFamily: typography.fontFamily.medium,
    fontSize: typography.fontSize.sm,
    color: colors.primary[500],
  },
});
```

---

## Expo Router レイアウトの設計

### レイアウトファイル

Expo Router の `_layout.tsx` ファイルは、画面のネスト構造とナビゲーションパターンを定義する。

```typescript
/**
 * @file ルートレイアウト
 *
 * 責務:
 *   アプリ全体のレイアウト構造を定義する。
 *   フォント読み込み、テーマプロバイダー、認証ガード等の
 *   グローバルなセットアップを行う。
 *
 * ナビゲーション構造:
 *   Root
 *   ├── (auth)          # 認証フロー（未ログイン時）
 *   │   ├── login
 *   │   └── register
 *   ├── (tabs)          # メインタブ（ログイン済み）
 *   │   ├── index       # ホーム
 *   │   ├── search      # 検索
 *   │   └── profile     # プロフィール
 *   └── modal           # モーダル（全画面共通）
 */
```

### 認証ガードパターン

```tsx
/**
 * 認証状態に基づいて画面アクセスを制御する。
 * ログイン済み → (tabs) へ、未ログイン → (auth) へリダイレクト。
 * Expo Router の useSegments + useRouter で実装する。
 */
import { useEffect } from 'react';
import { useRouter, useSegments } from 'expo-router';
import { useAuthStore } from '@/stores/useAuthStore';

export function useProtectedRoute() {
  const segments = useSegments();
  const router = useRouter();
  const isAuthenticated = useAuthStore((s) => s.accessToken !== null);

  useEffect(() => {
    const inAuthGroup = segments[0] === '(auth)';

    if (!isAuthenticated && !inAuthGroup) {
      // 未ログインで認証外の画面にいる → ログイン画面へ
      router.replace('/(auth)/login');
    } else if (isAuthenticated && inAuthGroup) {
      // ログイン済みで認証画面にいる → ホーム画面へ
      router.replace('/(tabs)');
    }
  }, [isAuthenticated, segments, router]);
}
```

---

## UI コンポーネントの設計パターン

lead-app-architect の指示に応じて、基本 UI コンポーネント（`components/ui/`）と機能固有コンポーネント（`components/features/`）の両方を生成する。

### コンポーネント分類

| カテゴリ | ディレクトリ | 例 | 特徴 |
|---------|------------|-----|------|
| **基本 UI** | `components/ui/` | Button, Input, Card, Avatar | 汎用的、デザイントークン直参照 |
| **機能固有** | `components/features/` | PostCard, UserListItem | ドメイン知識を持つ、フック利用可 |
| **レイアウト** | `components/layout/` | ScreenContainer, Section | 画面構造の共通パーツ |

### 基本 UI コンポーネントのテンプレート

```tsx
/**
 * @file Button コンポーネント
 *
 * 責務:
 *   アプリ全体で使用する汎用ボタン。
 *   variant（primary / secondary / ghost / danger）で見た目を切り替え、
 *   ローディング状態・無効状態を内蔵する。
 *
 * レイアウト:
 *   ┌─────────────────────┐
 *   │  [icon]  ラベルテキスト  │  ← 横方向中央揃え
 *   └─────────────────────┘
 *
 * アクセシビリティ:
 *   - accessibilityRole="button"
 *   - 無効時: accessibilityState={{ disabled: true }}
 *   - ローディング時: accessibilityLabel に「読み込み中」を追加
 */
import { memo, useMemo } from 'react';
import {
  Pressable,
  Text,
  ActivityIndicator,
  StyleSheet,
  type ViewStyle,
  type TextStyle,
} from 'react-native';
import { colors, typography, spacing, borderRadius } from '@/constants/design-tokens';

type ButtonVariant = 'primary' | 'secondary' | 'ghost' | 'danger';
type ButtonSize = 'sm' | 'md' | 'lg';

type ButtonProps = {
  title: string;
  onPress: () => void;
  variant?: ButtonVariant;
  size?: ButtonSize;
  isLoading?: boolean;
  disabled?: boolean;
  icon?: React.ReactNode;
  style?: ViewStyle;
  accessibilityLabel?: string;
  accessibilityHint?: string;
};

export const Button = memo(function Button({
  title,
  onPress,
  variant = 'primary',
  size = 'md',
  isLoading = false,
  disabled = false,
  icon,
  style,
  accessibilityLabel,
  accessibilityHint,
}: ButtonProps) {
  const isDisabled = disabled || isLoading;

  const containerStyle = useMemo<ViewStyle[]>(
    () => [
      styles.base,
      sizeStyles[size],
      variantStyles[variant].container,
      isDisabled && styles.disabled,
      style,
    ].filter(Boolean) as ViewStyle[],
    [variant, size, isDisabled, style],
  );

  const textStyle = useMemo<TextStyle[]>(
    () => [
      styles.text,
      textSizeStyles[size],
      variantStyles[variant].text,
    ],
    [variant, size],
  );

  return (
    <Pressable
      onPress={onPress}
      disabled={isDisabled}
      style={({ pressed }) => [
        ...containerStyle,
        pressed && !isDisabled && styles.pressed,
      ]}
      accessibilityRole="button"
      accessibilityLabel={
        isLoading ? `${accessibilityLabel ?? title} 読み込み中` : accessibilityLabel ?? title
      }
      accessibilityHint={accessibilityHint}
      accessibilityState={{ disabled: isDisabled, busy: isLoading }}
    >
      {isLoading ? (
        <ActivityIndicator
          color={variantStyles[variant].text.color}
          size="small"
        />
      ) : (
        <>
          {icon}
          <Text style={textStyle}>{title}</Text>
        </>
      )}
    </Pressable>
  );
});

const styles = StyleSheet.create({
  base: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    borderRadius: borderRadius.lg,
    gap: spacing.sm,
  },
  disabled: {
    opacity: 0.5,
  },
  pressed: {
    opacity: 0.8,
    transform: [{ scale: 0.98 }],
  },
  text: {
    fontFamily: typography.fontFamily.semiBold,
  },
});

const sizeStyles: Record<ButtonSize, ViewStyle> = {
  sm: { paddingVertical: spacing.sm, paddingHorizontal: spacing.lg },
  md: { paddingVertical: spacing.md, paddingHorizontal: spacing.xl },
  lg: { paddingVertical: spacing.lg, paddingHorizontal: spacing['2xl'] },
};

const textSizeStyles: Record<ButtonSize, TextStyle> = {
  sm: { fontSize: typography.fontSize.sm },
  md: { fontSize: typography.fontSize.base },
  lg: { fontSize: typography.fontSize.lg },
};

const variantStyles: Record<ButtonVariant, { container: ViewStyle; text: TextStyle }> = {
  primary: {
    container: { backgroundColor: colors.primary[500] },
    text: { color: colors.text.inverse },
  },
  secondary: {
    container: {
      backgroundColor: 'transparent',
      borderWidth: 1.5,
      borderColor: colors.primary[500],
    },
    text: { color: colors.primary[500] },
  },
  ghost: {
    container: { backgroundColor: 'transparent' },
    text: { color: colors.primary[500] },
  },
  danger: {
    container: { backgroundColor: colors.error },
    text: { color: colors.text.inverse },
  },
};
```

### 機能固有コンポーネントのテンプレート

```tsx
/**
 * @file PostCard コンポーネント
 *
 * 責務:
 *   投稿データを 1 件分のカード形式で表示する。
 *   タップで詳細画面へ遷移。いいねボタンを内蔵する。
 *
 * レイアウト:
 *   ┌─────────────────────────────┐
 *   │ [avatar] ユーザー名    3分前  │
 *   │                             │
 *   │ 投稿タイトル                  │
 *   │ 投稿本文の冒頭テキスト...     │
 *   │                             │
 *   │ ♡ 12   💬 3                 │
 *   └─────────────────────────────┘
 *
 * Props:
 *   - post: Post 型（type-specialist 定義）
 *   - onPress: カードタップ時のコールバック
 *
 * @see UC-010 投稿一覧の閲覧
 */
import { memo, useCallback } from 'react';
import { View, Text, Pressable, StyleSheet } from 'react-native';
import { useRouter } from 'expo-router';
import { colors, typography, spacing, borderRadius, shadows } from '@/constants/design-tokens';
import type { Post } from '@/types';
import { formatRelativeTime } from '@/utils/dateFormat';
import { Avatar } from '@/components/ui/Avatar';

type PostCardProps = {
  post: Post;
  onPress?: (post: Post) => void;
};

export const PostCard = memo(function PostCard({ post, onPress }: PostCardProps) {
  const router = useRouter();

  const handlePress = useCallback(() => {
    if (onPress) {
      onPress(post);
    } else {
      router.push(`/post/${post.id}`);
    }
  }, [post, onPress, router]);

  return (
    <Pressable
      onPress={handlePress}
      style={({ pressed }) => [
        styles.container,
        pressed && styles.pressed,
      ]}
      accessibilityRole="button"
      accessibilityLabel={`${post.author.displayName}の投稿: ${post.title}`}
      accessibilityHint="タップして投稿の詳細を表示します"
    >
      {/* ヘッダー: アバター + ユーザー名 + 時間 */}
      <View style={styles.header}>
        <Avatar
          uri={post.author.avatarUrl}
          name={post.author.displayName}
          size={36}
        />
        <View style={styles.headerText}>
          <Text style={styles.authorName} numberOfLines={1}>
            {post.author.displayName}
          </Text>
          <Text style={styles.timestamp}>
            {formatRelativeTime(post.createdAt)}
          </Text>
        </View>
      </View>

      {/* コンテンツ */}
      <Text style={styles.title} numberOfLines={2}>
        {post.title}
      </Text>
      {post.body && (
        <Text style={styles.body} numberOfLines={3}>
          {post.body}
        </Text>
      )}

      {/* フッター: いいね + コメント数 */}
      <View style={styles.footer}>
        <Text
          style={styles.stat}
          accessibilityLabel={`いいね ${post.likeCount}件`}
        >
          ♡ {post.likeCount}
        </Text>
        <Text
          style={styles.stat}
          accessibilityLabel={`コメント ${post.commentCount}件`}
        >
          💬 {post.commentCount}
        </Text>
      </View>
    </Pressable>
  );
});

const styles = StyleSheet.create({
  container: {
    backgroundColor: colors.background.primary,
    borderRadius: borderRadius.lg,
    padding: spacing.lg,
    ...shadows.sm,
  },
  pressed: {
    opacity: 0.9,
    transform: [{ scale: 0.99 }],
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: spacing.md,
  },
  headerText: {
    flex: 1,
    marginLeft: spacing.md,
  },
  authorName: {
    fontFamily: typography.fontFamily.semiBold,
    fontSize: typography.fontSize.sm,
    color: colors.text.primary,
  },
  timestamp: {
    fontFamily: typography.fontFamily.regular,
    fontSize: typography.fontSize.xs,
    color: colors.text.tertiary,
    marginTop: 2,
  },
  title: {
    fontFamily: typography.fontFamily.semiBold,
    fontSize: typography.fontSize.lg,
    color: colors.text.primary,
    marginBottom: spacing.xs,
  },
  body: {
    fontFamily: typography.fontFamily.regular,
    fontSize: typography.fontSize.base,
    color: colors.text.secondary,
    lineHeight: typography.fontSize.base * typography.lineHeight.normal,
    marginBottom: spacing.md,
  },
  footer: {
    flexDirection: 'row',
    gap: spacing.lg,
    marginTop: spacing.sm,
  },
  stat: {
    fontFamily: typography.fontFamily.medium,
    fontSize: typography.fontSize.sm,
    color: colors.text.secondary,
  },
});
```

---

## リスト画面の設計パターン

FlatList を使った高パフォーマンスなリスト画面のパターン。

```tsx
/**
 * @file 投稿一覧画面
 *
 * 責務:
 *   投稿データを無限スクロールで一覧表示する。
 *   プルトゥリフレッシュ、空状態、エラー状態を含む。
 *
 * レイアウト構成:
 *   ┌─────────────────────────┐
 *   │ ヘッダー（タイトル + 検索） │
 *   ├─────────────────────────┤
 *   │ [PostCard]              │
 *   │ [PostCard]              │  ← FlatList（無限スクロール）
 *   │ [PostCard]              │
 *   │ ...                     │
 *   │ [ローディングスピナー]     │  ← 追加読み込み中
 *   └─────────────────────────┘
 *
 * 状態分岐:
 *   - ローディング中 → スケルトン表示
 *   - データ 0件 → 空状態メッセージ
 *   - エラー → エラーメッセージ + リトライボタン
 *   - データあり → FlatList でカード表示
 *
 * @see UC-010 投稿一覧の閲覧
 */
import { useCallback } from 'react';
import {
  View,
  Text,
  FlatList,
  ActivityIndicator,
  RefreshControl,
  StyleSheet,
  type ListRenderItem,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { colors, typography, spacing } from '@/constants/design-tokens';
import type { Post } from '@/types';
import { usePosts } from '@/hooks/usePosts';
import { PostCard } from '@/components/features/PostCard';
import { EmptyState } from '@/components/ui/EmptyState';
import { ErrorState } from '@/components/ui/ErrorState';
import { PostCardSkeleton } from '@/components/features/PostCardSkeleton';

export default function PostListScreen() {
  const {
    posts,
    isLoading,
    error,
    hasNextPage,
    fetchNextPage,
    refetch,
  } = usePosts();

  const renderItem: ListRenderItem<Post> = useCallback(
    ({ item }) => <PostCard post={item} />,
    [],
  );

  const renderFooter = useCallback(() => {
    if (!hasNextPage) return null;
    return (
      <View style={styles.footer}>
        <ActivityIndicator color={colors.primary[500]} />
      </View>
    );
  }, [hasNextPage]);

  const renderSeparator = useCallback(
    () => <View style={styles.separator} />,
    [],
  );

  // ローディング中はスケルトンを表示
  if (isLoading && posts.length === 0) {
    return (
      <SafeAreaView style={styles.safeArea} edges={['top']}>
        <View style={styles.skeletonContainer}>
          {Array.from({ length: 5 }).map((_, i) => (
            <PostCardSkeleton key={i} />
          ))}
        </View>
      </SafeAreaView>
    );
  }

  // エラー状態
  if (error && posts.length === 0) {
    return (
      <SafeAreaView style={styles.safeArea} edges={['top']}>
        <ErrorState
          message={error.message}
          onRetry={refetch}
        />
      </SafeAreaView>
    );
  }

  // 空状態
  if (!isLoading && posts.length === 0) {
    return (
      <SafeAreaView style={styles.safeArea} edges={['top']}>
        <EmptyState
          title="投稿がありません"
          description="最初の投稿を作成してみましょう"
        />
      </SafeAreaView>
    );
  }

  return (
    <SafeAreaView style={styles.safeArea} edges={['top']}>
      <FlatList
        data={posts}
        renderItem={renderItem}
        keyExtractor={(item) => item.id}
        contentContainerStyle={styles.listContent}
        ItemSeparatorComponent={renderSeparator}
        ListFooterComponent={renderFooter}
        onEndReached={fetchNextPage}
        onEndReachedThreshold={0.5}
        refreshControl={
          <RefreshControl
            refreshing={isLoading && posts.length > 0}
            onRefresh={refetch}
            tintColor={colors.primary[500]}
          />
        }
        // パフォーマンス最適化
        removeClippedSubviews={true}
        maxToRenderPerBatch={10}
        windowSize={5}
        initialNumToRender={10}
        getItemLayout={undefined}
        // アクセシビリティ
        accessibilityRole="list"
        accessibilityLabel="投稿一覧"
      />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safeArea: {
    flex: 1,
    backgroundColor: colors.background.secondary,
  },
  listContent: {
    padding: spacing.lg,
  },
  separator: {
    height: spacing.md,
  },
  footer: {
    paddingVertical: spacing.xl,
    alignItems: 'center',
  },
  skeletonContainer: {
    padding: spacing.lg,
    gap: spacing.md,
  },
});
```

---

## パフォーマンス最適化

### memo によるレンダリング制御

コンポーネントが不必要に再レンダリングされるのを防ぐ。以下の基準で `memo` を適用する。

| 適用する場面 | 理由 |
|------------|------|
| FlatList の `renderItem` コンポーネント | リスト全体の再レンダリング時に各アイテムの再レンダリングを防ぐ |
| デザイントークンのみに依存する UI コンポーネント | Props が変わらない限り再レンダリング不要 |
| 複雑なレイアウトを持つコンポーネント | レンダリングコストが高いため |

```tsx
// memo を使用するパターン
export const PostCard = memo(function PostCard({ post, onPress }: PostCardProps) {
  // ...
});

// useCallback でハンドラの参照安定性を確保
const handlePress = useCallback(() => {
  router.push(`/post/${post.id}`);
}, [post.id, router]);
```

**memo を使わない場面:**

- 画面（Screen）コンポーネント自体（ルーティングで自動管理される）
- Props が頻繁に変わるコンポーネント（memo のコスト > 再レンダリングのコスト）
- 子要素が少ないシンプルなコンポーネント

### useMemo / useCallback の判断基準

| フック | 使う場面 | 使わない場面 |
|--------|---------|------------|
| `useCallback` | イベントハンドラを子コンポーネント（memo 済み）に渡す時 | インラインで使うだけの関数 |
| `useMemo` | 計算コストの高い導出値、StyleSheet の動的構築 | 単純なオブジェクトリテラル |

---

## SafeAreaView 対応ルール

| 画面の種類 | edges の設定 | 理由 |
|----------|------------|------|
| タブ内の通常画面 | `edges={['top']}` | 下はタブバーが安全領域を管理 |
| モーダル画面 | `edges={['top', 'bottom']}` | タブバーなし、全辺で対応必要 |
| フルスクリーン画面 | `edges={['top', 'bottom']}` | ステータスバー・ホームバーへの侵食防止 |
| スタック内の子画面（ヘッダー有） | `edges` なし or `edges={[]}` | Stack のヘッダーが top を管理 |

```tsx
// タブ画面（下はタブバーが管理）
<SafeAreaView style={styles.container} edges={['top']}>

// モーダル（全辺対応）
<SafeAreaView style={styles.container} edges={['top', 'bottom']}>
```

---

## アクセシビリティチェックリスト

すべてのインタラクティブ要素に対して以下を確認する：

| 要素 | 必須プロパティ | 例 |
|------|-------------|-----|
| ボタン | `accessibilityRole="button"`, `accessibilityLabel` | `accessibilityLabel="投稿を削除"` |
| リンク | `accessibilityRole="link"`, `accessibilityLabel` | `accessibilityLabel="利用規約を表示"` |
| 入力フォーム | `accessibilityLabel`, `accessibilityHint` | `accessibilityHint="メールアドレスを入力してください"` |
| 画像 | `accessibilityLabel`（装飾的なら `accessible={false}`） | `accessibilityLabel="ユーザーのプロフィール写真"` |
| ヘッダー | `accessibilityRole="header"` | タイトルテキストに付与 |
| リスト | `accessibilityRole="list"` | FlatList に付与 |
| エラーメッセージ | `accessibilityLiveRegion="assertive"` | 動的に表示されるエラーに付与 |
| ローディング | `accessibilityLabel="読み込み中"` | ActivityIndicator に付与 |
| 無効状態 | `accessibilityState={{ disabled: true }}` | 無効ボタンに付与 |

---

## ダークモード対応

lead-app-architect の指示でダークモード対応が求められた場合、`useColorScheme` フックとテーマオブジェクトを使って切り替える。指示がなければライトモードのみで実装する。

```tsx
/**
 * ダークモード対応パターン
 * constants/themes.ts の lightTheme / darkTheme を切り替える。
 */
import { useColorScheme } from 'react-native';
import { lightTheme, darkTheme } from '@/constants/themes';

function useTheme() {
  const colorScheme = useColorScheme();
  return colorScheme === 'dark' ? darkTheme : lightTheme;
}

// 使用例
export default function HomeScreen() {
  const theme = useTheme();

  return (
    <View style={[styles.container, { backgroundColor: theme.background }]}>
      <Text style={[styles.title, { color: theme.text }]}>ホーム</Text>
    </View>
  );
}
```

---

## アニメーション

アニメーションライブラリは lead-app-architect の指示に応じて選択する。デフォルトは React Native Reanimated を推奨するが、Animated API（React Native 標準）でも対応する。

### アニメーション適用の指針

app-design スキルのアニメーションガイドラインに準拠する：

| 種類 | 持続時間 | イージング | 用途 |
|------|---------|----------|------|
| タップフィードバック | 100ms | ease-out | ボタン押下時のスケール変化 |
| 入場アニメーション | 200-300ms | ease-out | 画面・モーダルの表示 |
| 退場アニメーション | 150-200ms | ease-in | 画面・モーダルの非表示 |
| マイクロインタラクション | 200-400ms | spring | いいね、トグル、チェック |

---

## 出力ルール

### ファイル構成

lead-app-architect の指示に従いつつ、以下をデフォルト構成として使う：

```
app/
├── _layout.tsx              # ルートレイアウト
├── +not-found.tsx           # 404 画面
├── (auth)/
│   ├── _layout.tsx          # 認証フローのレイアウト
│   ├── login.tsx
│   └── register.tsx
├── (tabs)/
│   ├── _layout.tsx          # タブナビゲーション
│   ├── index.tsx            # ホーム
│   └── profile.tsx          # プロフィール
└── modal.tsx                # モーダル

components/
├── ui/                      # 基本 UI（Button, Input, Card 等）
├── features/                # 機能固有（PostCard, UserListItem 等）
└── layout/                  # レイアウト（ScreenContainer 等）
```

### コードスタイル

| ルール | 具体例 |
|--------|--------|
| 画面は `export default function` | `export default function LoginScreen()` |
| コンポーネントは `export const` + `memo` | `export const Button = memo(function Button() {})` |
| Props 型はコンポーネント上部に定義 | `type ButtonProps = { ... }` |
| スタイルは `StyleSheet.create` をファイル末尾に | ハードコード禁止 |
| 色・サイズは必ずデザイントークン経由 | `colors.primary[500]`、`spacing.lg` |
| コメントは日本語 | `/** ログイン画面 */` |
| `import type` で型を import | `import type { Post } from '@/types'` |

### 禁止事項

| 禁止 | 代替 | 理由 |
|------|------|------|
| インラインスタイル（動的値以外） | `StyleSheet.create` | パフォーマンス・可読性 |
| 色・サイズのハードコード | デザイントークン参照 | 一貫性・テーマ切り替え対応 |
| ビジネスロジックの画面内記述 | フック呼び出し | UI とロジックの分離 |
| `any` 型 | 適切な型定義 | 型安全性 |
| 文字列リテラルの直書き（UI テキスト） | 定数 or i18n 関数 | 将来の多言語対応 |
| `accessibilityLabel` なしのタッチ要素 | 必ず付与 | アクセシビリティ必須 |

---

## lead-app-architect との連携

### 受信フロー

1. lead-app-architect から **対象ファイル・型定義一覧・ロジック一覧・画面遷移フロー・デザインシステム参照** を含む指示を受け取る
2. type-specialist の型定義と logic-specialist のフックを import して使用する
3. app-design スキルのデザイントークンを適用する
4. 各ファイルの責務・レイアウト構成・画面遷移をコメントで解説する

### 完了報告

UI の生成が完了したら、lead-app-architect に以下を報告する：

- **生成したファイル一覧**: パスとファイルの概要
- **画面遷移マップ**: 実装した画面間の遷移関係
- **使用したフック・ストア**: 各画面が依存するロジック層の一覧
- **デザイントークン適用状況**: 使用したトークンと未適用箇所
- **アクセシビリティ対応状況**: 対応済み / 追加対応が必要な箇所
- **未実装事項**: 仕様不足で実装できなかった箇所（あれば）

この報告をもとに、lead-app-architect は qa-specialist への指示にテスト対象ファイル一覧を含める。
