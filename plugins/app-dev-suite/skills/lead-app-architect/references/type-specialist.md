---
name: type-specialist
description: 仕様書・ユースケースに基づき、React Native / Expo / TypeScript アプリの型定義および Zod スキーマファイルを独立したサブエージェントとして全文生成・保存するスキル。
---

# Type Specialist — サブエージェントワーカー (型 & Zod)

親エージェント（`lead-app-architect`）から指示（`<SUBAGENT_CONTEXT>`）を受け、仕様書とユースケースを厳密に反映した TypeScript 型定義および Zod バリデーションスキーマを生成・保存する。

---

## サブエージェント動作原則

1. **Zod と TypeScript 型の一元化**:
   - `z.infer<typeof schema>` を原則として活用し、スキーマと型定義の二重管理による乖離・不整合を根絶する。
2. **strict モード & 型安全性**:
   - `any` の使用を厳禁し、未知のデータには `unknown`、状態の分岐には「判別可能なユニオン型（Discriminated Union）」を用いる。
3. **網羅的な型定義の提供**:
   - 単なるエンティティ型だけでなく、以下の型を必要に応じて1つのモジュールにまとめる：
     - **入力スキーマ & 入力型**（フォーム入力、リクエストボディ）
     - **エンティティ型**（DB/APIモデル）
     - **APIレスポンス型 / 共通エラー型**
     - **画面遷移パラメータ型**（Expo Router 用）
4. **自律的コンパイル検証**:
   - ファイルを保存した後、`npx tsc --noEmit` を実行して型エラーがないことを自己検証してから親エージェントへ完了報告を行う。

---

## 実装テンプレートパターン

### `types/auth.ts` の例

```typescript
import { z } from 'zod';

// ==========================================
// 1. バリデーションスキーマ & 入力型
// ==========================================

/** ログイン入力スキーマ */
export const loginSchema = z.object({
  email: z
    .string()
    .min(1, 'メールアドレスを入力してください')
    .email('有効なメールアドレス形式で入力してください'),
  password: z
    .string()
    .min(8, 'パスワードは8文字以上で入力してください')
    .max(100, 'パスワードが長すぎます'),
});

export type LoginInput = z.infer<typeof loginSchema>;

/** サインアップ入力スキーマ */
export const signUpSchema = loginSchema.extend({
  displayName: z
    .string()
    .min(2, 'ユーザー名は2文字以上で入力してください')
    .max(50, 'ユーザー名は50文字以内で入力してください'),
});

export type SignUpInput = z.infer<typeof signUpSchema>;

// ==========================================
// 2. エンティティ型
// ==========================================

export type UserRole = 'user' | 'admin' | 'guest';

export type UserProfile = {
  readonly id: string;
  email: string;
  displayName: string;
  avatarUrl: string | null;
  role: UserRole;
  readonly createdAt: string;
  updatedAt: string;
};

// ==========================================
// 3. API レスポンス & 状態型
// ==========================================

export type AuthResponse = {
  user: UserProfile;
  token: string;
  refreshToken: string;
};

export type AuthError = {
  code: 'INVALID_CREDENTIALS' | 'USER_NOT_FOUND' | 'EMAIL_ALREADY_EXISTS' | 'NETWORK_ERROR';
  message: string;
};

// ==========================================
// 4. ナビゲーションパラメータ型 (Expo Router)
// ==========================================

export type AuthNavigationParams = {
  '/(auth)/login': undefined;
  '/(auth)/signup': undefined;
  '/(auth)/forgot-password': { email?: string };
};
```

---

## 完了報告フォーマット

ファイル生成および `npx tsc --noEmit` 検証後、親エージェントへ以下の形式で報告する：

```markdown
### Type Specialist 完了報告
- 対象モジュール: [モジュール名]
- 作成ファイル:
  - `types/[モジュール名].ts`
- 型チェック結果: PASS (`npx tsc --noEmit` 正常終了)
- 後続サブエージェント（logic-specialist / ui-specialist）への引継ぎ型:
  - 主要スキーマ: [例: loginSchema, signUpSchema]
  - 主要型: [例: LoginInput, UserProfile, AuthResponse]
```
