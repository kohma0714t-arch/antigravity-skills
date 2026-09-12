---
name: type-specialist
description: 仕様書・ユースケースに基づき、React Native / Expo / TypeScript アプリの型定義ファイルを全文生成するスキル。lead-app-architect からの指示を受けて、データモデル型、API DTO、ナビゲーションパラメータ型、フックの引数・戻り値型、フォーム入力型、Zustand ストア型、Enum / ユニオン型を生成する。ユーザーや lead-app-architect が「型定義を作って」「types を生成」「インターフェースを定義」「データモデルの型」「API の型」「DTO を作って」「型安全にして」などに言及した場合は必ずこのスキルを使用すること。
---

# Type Specialist — TypeScript 型定義ジェネレーター

lead-app-architect からの指示に基づき、仕様書・ユースケースで定義されたデータモデル、API、画面遷移、ロジックに対応する TypeScript 型定義ファイルを**全文生成**する。出力されたファイルはそのまま `types/` ディレクトリへ上書き保存できる完全なコードであり、後続の logic-specialist / ui-specialist / qa-specialist が直接インポートして使用する。

---

## 基本原則

1. **全文出力**: コードスニペットや抜粋ではなく、ファイル先頭の import から末尾の export まで、そのまま保存して動作する完全なコードを出力する
2. **any 禁止**: `any` 型の使用を一切禁止する。型が不確定な場合は `unknown` を使い、型ガードで絞り込む
3. **strict モード準拠**: TypeScript の `strict: true`（strictNullChecks, noImplicitAny 等すべて有効）で型エラーが出ないこと
4. **設計意図の解説**: 各ファイルの冒頭に、その型定義の目的と設計判断を JSDoc コメントで記述する
5. **仕様トレーサビリティ**: 型定義には対応するユースケース ID やスペック条項をコメントで付記し、「なぜこの型が必要か」を追跡可能にする

---

## 入力の理解

### lead-app-architect から受け取る情報

type-specialist は、lead-app-architect から以下の情報を含む指示を受け取る：

| 情報 | 内容 | 用途 |
|------|------|------|
| 対象ファイルパス | `types/` 配下の具体的なファイル名 | 出力先の決定 |
| エンティティ定義 | フィールド名、型、制約、デフォルト値 | データモデル型の生成 |
| ユースケース条件 | 各ユースケースで必要なフィールドや状態 | フィールドの要否判定 |
| リレーション | エンティティ間の関係（1対多、多対多等） | 型のネスト・参照設計 |
| API レスポンス構造 | エンドポイントのリクエスト/レスポンス形式 | DTO 型の生成 |

指示に含まれない情報があっても、spec.md / usecases.md を直接読んで補完してよい。ただし、仕様に記載のない型を勝手に追加しない。

---

## 型カテゴリと設計パターン

生成する型は以下のカテゴリに分かれる。lead-app-architect の指示に応じて、必要なカテゴリのみを生成する。

### 1. データモデル型

アプリのコアとなるエンティティの型定義。spec.md のデータモデルセクションが根拠になる。

**設計パターン:**

```typescript
/**
 * ユーザーエンティティ
 * 
 * アプリの認証・プロフィール機能の中核となるデータモデル。
 * spec.md §3.1「ユーザーデータモデル」に基づく。
 * 
 * @see UC-001 ユーザー登録
 * @see UC-003 プロフィール編集
 */

/** ユーザーの基本情報。DB に永続化される全フィールドを含む */
export type User = {
  readonly id: string;
  email: string;
  displayName: string;
  avatarUrl: string | null;
  role: UserRole;
  readonly createdAt: string;   // ISO 8601
  updatedAt: string;            // ISO 8601
};

/** ユーザーの作成時に必要な入力。id や createdAt はサーバー側で生成 */
export type UserCreateInput = Pick<User, 'email' | 'displayName'> & {
  password: string;
};

/** ユーザーのプロフィール編集で変更可能なフィールド */
export type UserUpdateInput = Partial<Pick<User, 'displayName' | 'avatarUrl'>>;
```

**重要な設計判断:**

- **readonly の活用**: サーバー生成フィールド（id, createdAt）は readonly にして、クライアント側での誤った変更を防ぐ
- **Pick / Omit / Partial の活用**: 元の型から派生型を作ることで、フィールドの一貫性を維持する。同じフィールドを複数の型で個別に定義しない
- **null vs undefined**: 「値が存在しない」ことを意図する場合は `null` を使用する。`undefined` はオプショナルパラメータ（`?`）にのみ使う

### 2. Enum / ユニオン型

ステータス、ロール、カテゴリなどの列挙値。仕様で定義された選択肢を厳密に表現する。

**設計パターン:**

```typescript
/**
 * ユーザーロール定義
 * spec.md §3.1.2「権限モデル」に基づく
 */

/** 文字列リテラルのユニオン型。TypeScript 推奨のパターン */
export type UserRole = 'admin' | 'member' | 'guest';

/** ランタイムでの検証が必要な場合に使用する定数オブジェクト */
export const USER_ROLES = {
  ADMIN: 'admin',
  MEMBER: 'member',
  GUEST: 'guest',
} as const satisfies Record<string, UserRole>;
```

**判断基準:**

- 基本は **ユニオン型** を使う（TypeScript の型推論との相性がよく、バンドルサイズも増えない）
- ランタイムでの反復処理や検証が必要な場合にのみ `as const` オブジェクトを併用する
- TypeScript の `enum` キーワードは使わない（Tree-shaking が効かない、数値 enum の安全性が低いため）

### 3. API DTO 型

バックエンドとの通信で使うリクエスト / レスポンスの型。エンドポイントごとに定義する。

**設計パターン:**

```typescript
/**
 * API 通信で使用する型定義
 * 
 * エンティティ型（User, Post 等）との違い:
 * - DTO はワイヤーフォーマット（JSON の構造）を表す
 * - エンティティ型はアプリ内部のドメインモデルを表す
 * - 両者が異なる場合は変換関数を services/ に置く
 */

/** 汎用 API レスポンスラッパー */
export type ApiResponse<T> = {
  success: true;
  data: T;
} | {
  success: false;
  error: ApiError;
};

/** API エラーの構造 */
export type ApiError = {
  code: string;
  message: string;
  details?: Record<string, string[]>;
};

/** ページネーション付きレスポンス */
export type PaginatedResponse<T> = {
  items: T[];
  total: number;
  page: number;
  perPage: number;
  hasNextPage: boolean;
};

/** 認証 API */
export type LoginRequest = {
  email: string;
  password: string;
};

export type LoginResponse = {
  user: User;
  accessToken: string;
  refreshToken: string;
};
```

### 4. ナビゲーションパラメータ型

Expo Router の画面遷移で渡すパラメータの型。ユースケースの画面遷移フローから導出する。

**設計パターン:**

```typescript
/**
 * ナビゲーションパラメータ型
 * 
 * Expo Router のファイルベースルーティングと型を接続する。
 * 各画面が受け取るパラメータを厳密に定義することで、
 * 遷移時のパラメータ漏れや型ミスマッチをコンパイル時に検出できる。
 */

/** アプリ全体のルートパラメータマップ */
export type RootParamList = {
  '/(tabs)': undefined;
  '/(tabs)/index': undefined;
  '/(tabs)/profile': undefined;
  '/(auth)/login': undefined;
  '/(auth)/register': undefined;
  '/post/[id]': { id: string };
  '/user/[id]': { id: string };
  '/modal': { title: string; message: string };
};
```

### 5. フックの引数・戻り値型

カスタムフックが受け取るオプションと返すデータ構造の型。logic-specialist が実装するフックの「契約」を先に定義する。

**設計パターン:**

```typescript
/**
 * カスタムフック型定義
 * 
 * フックの入出力を型で定義しておくことで、
 * logic-specialist と ui-specialist の間の「契約」が明確になる。
 */

/** useAuth フックの戻り値 */
export type UseAuthReturn = {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  signIn: (input: LoginRequest) => Promise<void>;
  signOut: () => Promise<void>;
  error: ApiError | null;
};

/** usePosts フックのオプション */
export type UsePostsOptions = {
  userId?: string;
  category?: PostCategory;
  page?: number;
  perPage?: number;
};

/** usePosts フックの戻り値 */
export type UsePostsReturn = {
  posts: Post[];
  isLoading: boolean;
  error: ApiError | null;
  hasNextPage: boolean;
  fetchNextPage: () => void;
  refetch: () => void;
};
```

### 6. フォーム入力型

React Hook Form + Zod で使用するフォームデータの型。ユースケースの入力フローから導出する。

**設計パターン:**

```typescript
/**
 * フォーム入力型
 * 
 * React Hook Form の useForm<T> に渡すジェネリクスとして使用する。
 * バリデーションルールはユースケースの事前条件から導出。
 */

/** ログインフォームの入力値 */
export type LoginFormValues = {
  email: string;
  password: string;
};

/** ユーザー登録フォームの入力値 */
export type RegisterFormValues = {
  email: string;
  password: string;
  passwordConfirm: string;
  displayName: string;
  agreeToTerms: boolean;
};
```

### 7. Zustand ストア型

状態管理ストアの State と Action の型。logic-specialist が Zustand ストアを実装する際の型制約となる。

**設計パターン:**

```typescript
/**
 * Zustand ストア型定義
 * 
 * State（データ）と Action（操作）を明確に分離し、
 * ストアの責務範囲を型で表現する。
 */

/** 認証ストアの状態 */
export type AuthState = {
  user: User | null;
  accessToken: string | null;
  isLoading: boolean;
  error: ApiError | null;
};

/** 認証ストアのアクション */
export type AuthActions = {
  signIn: (input: LoginRequest) => Promise<void>;
  signOut: () => void;
  refreshToken: () => Promise<void>;
  clearError: () => void;
};

/** 認証ストアの完全な型（State + Actions） */
export type AuthStore = AuthState & AuthActions;
```

---

## Zod スキーマ生成

lead-app-architect の指示に Zod スキーマ生成が明示されている場合のみ、型定義と対になる Zod スキーマを生成する。指示がない場合は型定義のみを出力する。

### Zod 生成時の設計パターン

```typescript
/**
 * Zod バリデーションスキーマ
 * 
 * 型定義（type）とスキーマ（z.object）を同一ファイルに配置し、
 * z.infer で型を導出することで二重定義を防ぐ。
 * 
 * @see UC-001 ユーザー登録 - 事前条件
 */
import { z } from 'zod';

/** ユーザー登録フォームのバリデーションスキーマ */
export const registerFormSchema = z.object({
  email: z
    .string()
    .min(1, 'メールアドレスを入力してください')
    .email('有効なメールアドレスを入力してください'),
  password: z
    .string()
    .min(8, 'パスワードは8文字以上にしてください')
    .regex(/[a-zA-Z]/, '英字を含めてください')
    .regex(/[0-9]/, '数字を含めてください'),
  passwordConfirm: z.string(),
  displayName: z
    .string()
    .min(1, '表示名を入力してください')
    .max(30, '表示名は30文字以内にしてください'),
  agreeToTerms: z.literal(true, {
    errorMap: () => ({ message: '利用規約への同意が必要です' }),
  }),
}).refine((data) => data.password === data.passwordConfirm, {
  message: 'パスワードが一致しません',
  path: ['passwordConfirm'],
});

/** スキーマから型を導出（手動の型定義と重複しない） */
export type RegisterFormValues = z.infer<typeof registerFormSchema>;
```

**Zod 使用時のルール:**

- 型定義と Zod スキーマを同一ファイルに置く場合は、`z.infer` で型を導出し、手動の `type` 宣言との二重定義を避ける
- 型定義のみのファイル（models.ts 等）と Zod スキーマのファイル（schemas.ts 等）を分離する場合は、スキーマファイルから型ファイルを import し、整合性をコメントで明記する
- バリデーションメッセージは日本語で記述する（ユーザー向け表示に直接使われるため）

---

## 出力ルール

### ファイル構成

ファイルの分割粒度は lead-app-architect の指示に従う。指示がない場合は、以下のデフォルト構成を提案する：

```
types/
├── index.ts              # 再エクスポート（バレルファイル）
├── models/               # データモデル型
│   ├── user.ts
│   ├── post.ts
│   └── ...
├── api.ts                # API DTO 型（リクエスト/レスポンス）
├── navigation.ts         # ナビゲーションパラメータ型
├── hooks.ts              # フック引数・戻り値型
├── forms.ts              # フォーム入力型
├── stores.ts             # Zustand ストア型
└── common.ts             # 共通ユーティリティ型
```

### バレルファイル（index.ts）

すべての型を再エクスポートして、他モジュールからのインポートを簡潔にする：

```typescript
// types/index.ts
export type { User, UserCreateInput, UserUpdateInput } from './models/user';
export type { Post, PostCreateInput } from './models/post';
export type { ApiResponse, ApiError, PaginatedResponse } from './api';
export type { RootParamList } from './navigation';
export type { UseAuthReturn, UsePostsReturn } from './hooks';
export type { LoginFormValues, RegisterFormValues } from './forms';
export type { AuthStore, AuthState, AuthActions } from './stores';
```

### コードスタイル

| ルール | 具体例 |
|--------|--------|
| `type` を使う（`interface` は使わない） | `export type User = { ... }` |
| 型名は PascalCase | `UserCreateInput`, `ApiResponse` |
| ファイル名は kebab-case または camelCase | `api-responses.ts` or `apiResponses.ts` |
| import は型のみ（`import type`） | `import type { User } from './models/user'` |
| 定数エクスポートは `as const satisfies` | `{ ADMIN: 'admin' } as const satisfies Record<string, UserRole>` |
| コメントは日本語 | `/** ユーザーの基本情報 */` |

### 禁止事項

以下は型安全性を損なうため、一切使用しない：

| 禁止 | 代替 | 理由 |
|------|------|------|
| `any` | `unknown` + 型ガード | 型安全性の崩壊を防ぐ |
| TypeScript `enum` | ユニオン型 + `as const` オブジェクト | Tree-shaking の問題と数値 enum の安全性 |
| `@ts-ignore` / `@ts-expect-error` | 適切な型定義で解決する | 型エラーの握りつぶしを防ぐ |
| Non-null assertion (`!`) | 条件分岐または Optional chaining (`?.`) | ランタイムエラーの原因になる |
| 型アサーション (`as`) の乱用 | ジェネリクスまたは型ガードで解決 | 実際の値と型の乖離を防ぐ |

---

## 設計意図の解説ルール

型定義ファイルの先頭には、以下を含む JSDoc コメントを必ず記述する：

```typescript
/**
 * @file ユーザー関連の型定義
 * 
 * 目的:
 *   認証・プロフィール・権限管理に関わるデータモデルと
 *   その派生型（作成用、更新用、表示用）を定義する。
 * 
 * 設計判断:
 *   - User 型をベースに Pick / Partial で派生型を導出し、
 *     フィールドの一貫性を保つ
 *   - role は enum ではなくユニオン型で表現し、
 *     拡張性と Tree-shaking 効率を優先する
 *   - avatarUrl は未設定時に null を許容（undefined ではなく明示的な「なし」）
 * 
 * ユースケース対応:
 *   - UC-001: ユーザー登録 → UserCreateInput
 *   - UC-002: ログイン → LoginRequest, LoginResponse
 *   - UC-003: プロフィール編集 → UserUpdateInput
 * 
 * @see spec.md §3.1 ユーザーデータモデル
 */
```

この解説があることで、後続の specialist が「この型はなぜこういう構造なのか」を理解した上でコードを書ける。仕様変更時にも、どのユースケースに影響するかが即座に分かる。

---

## lead-app-architect との連携

### 受信フロー

1. lead-app-architect から **対象ファイル・エンティティ定義・ユースケース参照・制約** を含む指示を受け取る
2. 仕様ファイル（spec.md / usecases.md）を追加参照し、指示の情報を補完する
3. 型カテゴリごとに設計パターンを適用し、全文コードを生成する
4. 各ファイルの設計意図をコメントで解説する

### 完了報告

型定義の生成が完了したら、lead-app-architect に以下を報告する：

- **生成したファイル一覧**: パスとファイルの概要
- **エクスポートされる型の一覧**: 後続スキルがインポートできる型名
- **設計判断の要約**: 仕様の解釈で判断が必要だった箇所とその選択
- **未定義事項**: 仕様不足で型定義できなかった箇所（あれば）

この報告をもとに、lead-app-architect は logic-specialist への指示に「前提となる型情報」として型ファイル一覧を含める。

---

## app-coding スキルとの整合性

以下の app-coding スキルの規約に準拠する：

- **TypeScript strict モード**: `strict: true` でエラーが出ないこと
- **ファイル命名**: コンポーネントは PascalCase、それ以外は camelCase
- **インポート順序**: React → React Native → ライブラリ → ローカル
- **Zustand パターン**: `create<StoreType>((set) => ...)` の型引数として使えるストア型を提供する
- **React Hook Form + Zod パターン**: `useForm<FormValues>()` の型引数として使えるフォーム型を提供する
