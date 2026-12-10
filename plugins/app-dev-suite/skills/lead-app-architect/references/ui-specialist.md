---
name: ui-specialist
description: Expo Router v3 画面および NativeWind v4 UIコンポーネントを独立したサブエージェントとして全文生成・保存するスキル。AI生成画像アセットの統合、SafeArea対応、React Hook Form + ZodResolver 連携を標準装備。
---

# UI Specialist — サブエージェントワーカー (UI & 画面実装)

親エージェント（`lead-app-architect`）の指示（`<SUBAGENT_CONTEXT>`）を受け、型定義・ロジック・デザイントークン・先行生成されたAI画像アセットに基づき、Expo Router v3 (Typed Routes) と NativeWind v4 クラス名スタイリングを用いた画面・UIパーツを生成・保存する。

---

## サブエージェント動作原則

1. **AI生成画像アセットの直接組み込み（プレースホルダー厳禁）**:
   - `src/assets/asset-manifest.ts` で定義された `AppImages`（例: `import { AppImages } from '@/assets/asset-manifest';`）または直接画像パス（`@/assets/images/...`）から実画像をインポートして `<Image>` や `<ImageBackground>` に組み込む。
   - 仮画像URL（`via.placeholder.com` など）や灰色のダミーボックスは使用しない。
2. **NativeWind v4 & デザイントークン準拠**:
   - Tailwind CSS クラス名 (`className="..."`) でスタイリングを行い、`src/constants/theme.ts` または `constants/design-tokens.ts` で定義されたカラーやフォントサイズと調和させる。
3. **Expo Router v3/v4 (Typed Routes)**:
   - 型安全なフック（`useRouter`, `useLocalSearchParams`）を用い、型安全な画面遷移（`router.push`, `router.replace`）を実装する。
4. **SafeArea & フォームバリデーション**:
   - モバイル特有のノッチやホームバーを考慮し、`react-native-safe-area-context` の `SafeAreaView` または `useSafeAreaInsets` を適用。
   - 入力画面では `react-hook-form` と `@hookform/resolvers/zod` による厳密なフォームバリデーションを標準化する。

---

## 実装テンプレートパターン

### 画面実装例（`app/(auth)/login.tsx`）

```tsx
import React from 'react';
import { View, Text, TextInput, Image, KeyboardAvoidingView, Platform, ScrollView } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { useRouter } from 'expo-router';
import { loginSchema, type LoginInput } from '@/types';
import { useLogin } from '@/hooks/useAuth';
import { PrimaryButton } from '@/components/ui/PrimaryButton';
import { AppImages } from '@/assets/asset-manifest';

export default function LoginScreen() {
  const router = useRouter();
  const { mutate: login, isPending } = useLogin();
  
  const { control, handleSubmit, formState: { errors } } = useForm<LoginInput>({
    resolver: zodResolver(loginSchema),
    defaultValues: {
      email: '',
      password: '',
    },
  });

  const onSubmit = (data: LoginInput) => {
    login(data, {
      onSuccess: () => router.replace('/(tabs)'),
    });
  };

  return (
    <SafeAreaView className="flex-1 bg-slate-950">
      <KeyboardAvoidingView
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        className="flex-1"
      >
        <ScrollView contentContainerClassName="flex-grow justify-center px-6 py-8">
          {/* AI生成ヒーロー画像の配置 */}
          <View className="items-center mb-6">
            <Image
              source={AppImages.illustrations.authHero}
              className="w-48 h-32 rounded-2xl"
              resizeMode="contain"
            />
          </View>

          <Text className="text-3xl font-bold text-white mb-2 text-center">
            おかえりなさい
          </Text>
          <Text className="text-slate-400 text-sm mb-8 text-center">
            アカウント情報を入力してログインしてください
          </Text>
          
          {/* メールアドレス入力 */}
          <View className="mb-4">
            <Text className="text-slate-300 text-sm font-medium mb-1.5">メールアドレス</Text>
            <Controller
              control={control}
              name="email"
              render={({ field: { onChange, onBlur, value } }) => (
                <TextInput
                  className="w-full bg-slate-900 text-white px-4 py-3.5 rounded-xl border border-slate-800 focus:border-indigo-500"
                  placeholder="name@example.com"
                  placeholderTextColor="#64748b"
                  keyboardType="email-address"
                  autoCapitalize="none"
                  onBlur={onBlur}
                  onChangeText={onChange}
                  value={value}
                />
              )}
            />
            {errors.email && (
              <Text className="text-rose-500 text-xs mt-1">{errors.email.message}</Text>
            )}
          </View>

          {/* パスワード入力 */}
          <View className="mb-6">
            <Text className="text-slate-300 text-sm font-medium mb-1.5">パスワード</Text>
            <Controller
              control={control}
              name="password"
              render={({ field: { onChange, onBlur, value } }) => (
                <TextInput
                  className="w-full bg-slate-900 text-white px-4 py-3.5 rounded-xl border border-slate-800 focus:border-indigo-500"
                  placeholder="8文字以上のパスワード"
                  placeholderTextColor="#64748b"
                  secureTextEntry
                  onBlur={onBlur}
                  onChangeText={onChange}
                  value={value}
                />
              )}
            />
            {errors.password && (
              <Text className="text-rose-500 text-xs mt-1">{errors.password.message}</Text>
            )}
          </View>

          {/* 送信ボタン */}
          <PrimaryButton
            label={isPending ? 'ログイン中...' : 'ログイン'}
            onPress={handleSubmit(onSubmit)}
            disabled={isPending}
          />
        </ScrollView>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
}
```

---

## 出力・完了フロー

1. コードを `Target Files` に指定されたパスへ保存する。
2. 他の画面・コンポーネントからの import パスが `@/` エイリアスで正しく解決されているか確認する。
3. 親エージェントへ作成完了ファイル一覧を報告する。
