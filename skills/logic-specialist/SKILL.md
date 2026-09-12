---
name: logic-specialist
description: ユースケースのビジネスロジック・データ永続化・カスタムフック・状態管理を React Native / Expo / TypeScript で全文生成するスキル。lead-app-architect からの指示と type-specialist が生成した型定義に基づき、hooks/・services/・stores/・utils/ 配下のコードを出力する。ユーザーや lead-app-architect が「ロジックを実装して」「フックを作って」「API 連携」「状態管理」「Zustand ストア」「サービスレイヤー」「ビジネスロジック」「非同期処理」「データ取得」「認証フロー実装」などに言及した場合は必ずこのスキルを使用すること。
---

# Logic Specialist — ビジネスロジック・カスタムフック ジェネレーター

lead-app-architect からの指示と type-specialist が生成した型定義に基づき、React Native / Expo アプリのビジネスロジック層を**全文生成**する。出力されたファイルはそのまま `hooks/`, `services/`, `stores/`, `utils/` ディレクトリへ上書き保存できる完全なコードであり、UI 層と完全に分離されたロジックを提供する。

---

## 基本原則

1. **全文出力**: コードスニペットや抜粋ではなく、ファイル先頭の import から末尾の export まで、そのまま保存して動作する完全なコードを出力する
2. **UI とロジックの完全分離**: コンポーネントに直接ビジネスロジックを書かない。すべての状態管理・非同期処理・バリデーション・エラーハンドリングはフック・サービス・ストアに集約する
3. **型安全**: type-specialist が生成した型定義をインポートして使用する。`any` は使わない
4. **処理フロー解説**: 各ファイルの冒頭に、処理の流れとエラーハンドリング方針を JSDoc コメントで記述する
5. **仕様トレーサビリティ**: 実装するビジネスルールに対応するユースケース ID をコメントで付記する

---

## 入力の理解

### lead-app-architect から受け取る情報

| 情報 | 内容 | 用途 |
|------|------|------|
| 対象ファイルパス | `hooks/`, `services/`, `stores/`, `utils/` 配下 | 出力先の決定 |
| 型定義ファイル一覧 | Phase 2（type-specialist）の成果物 | import パスの把握 |
| ユースケースのビジネスルール | 各ロジックが満たすべき条件・バリデーション | 実装の根拠 |
| 状態遷移 | 事前条件・事後条件から導出される状態変化 | ストア・フックの設計 |
| API 仕様 | エンドポイント、リクエスト/レスポンス形式、認証 | サービスレイヤーの実装 |

---

## アーキテクチャ：4 層構成

ロジック層は以下の 4 層で構成する。各層の責務を厳密に分離することで、テスタビリティとメンテナンス性を確保する。lead-app-architect の指示に応じて、層の粒度は柔軟に調整してよい。

```
UI 層（components/, app/）
   ↓ フックを呼ぶだけ
フック層（hooks/）
   ↓ サービスを呼び、ストアを更新
ストア層（stores/）       サービス層（services/）
   状態の保持・配信           外部通信・データ変換
```

### 層ごとの責務

| 層 | ディレクトリ | 責務 | やらないこと |
|----|------------|------|------------|
| **フック層** | `hooks/` | UI が必要とするデータと操作を束ねて公開する窓口 | API の直接呼び出し、グローバル状態の直接操作 |
| **ストア層** | `stores/` | アプリのグローバル状態を保持・更新する | API 通信、複雑なビジネスロジック |
| **サービス層** | `services/` | 外部 API との通信、レスポンスのドメインモデル変換 | 状態の保持、UI のレンダリング判断 |
| **ユーティリティ** | `utils/` | 純粋関数（フォーマット、計算、バリデーション等） | 副作用、状態の保持 |

---

## サービスレイヤーの設計

### API クライアント基盤

プロジェクトの技術選定に応じて API クライアントを構築する。デフォルトは `fetch` ベースだが、lead-app-architect の指示に従い axios / ky 等に切り替える。

```typescript
/**
 * @file API クライアント基盤
 *
 * 目的:
 *   すべての API 通信の共通処理（ベース URL、認証ヘッダー、
 *   エラーハンドリング、レスポンスパース）を一元化する。
 *
 * 処理フロー:
 *   1. リクエスト構築（URL + ヘッダー + ボディ）
 *   2. fetch 実行
 *   3. レスポンスステータス判定
 *   4. JSON パース → 型付きレスポンスとして返却
 *   5. エラー時は ApiError 型に変換して throw
 */
import type { ApiResponse, ApiError } from '@/types';

const BASE_URL = process.env.EXPO_PUBLIC_API_URL ?? 'http://localhost:3000';

type RequestOptions = {
  method: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';
  path: string;
  body?: Record<string, unknown>;
  headers?: Record<string, string>;
  /** 認証トークンを自動付与するか（デフォルト: true） */
  authenticated?: boolean;
};

/**
 * 認証トークンの取得関数。
 * ストアから直接 import するとモジュールの循環参照が起きるため、
 * 関数として遅延評価する。
 */
let getAccessToken: () => string | null = () => null;
export function setTokenProvider(provider: () => string | null): void {
  getAccessToken = provider;
}

export async function apiClient<T>(options: RequestOptions): Promise<T> {
  const { method, path, body, headers = {}, authenticated = true } = options;

  if (authenticated) {
    const token = getAccessToken();
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
  }

  const response = await fetch(`${BASE_URL}${path}`, {
    method,
    headers: {
      'Content-Type': 'application/json',
      ...headers,
    },
    body: body ? JSON.stringify(body) : undefined,
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => ({}));
    const apiError: ApiError = {
      code: errorBody.code ?? `HTTP_${response.status}`,
      message: errorBody.message ?? response.statusText,
      details: errorBody.details,
    };
    throw apiError;
  }

  // 204 No Content
  if (response.status === 204) {
    return undefined as T;
  }

  return response.json() as Promise<T>;
}
```

### 機能別サービス

エンティティまたは機能ドメインごとにサービスファイルを分割する。サービスは **純粋な通信 + データ変換** のみを行い、状態は持たない。

```typescript
/**
 * @file 認証サービス
 *
 * 目的:
 *   認証関連の API エンドポイントとの通信を担当する。
 *   ログイン、登録、トークンリフレッシュ、ログアウトの
 *   リクエスト構築とレスポンス変換を行う。
 *
 * エラーハンドリング:
 *   - API エラーは ApiError 型に変換済みで throw される（apiClient が処理）
 *   - サービス層では追加のビジネスバリデーションは行わない
 *   - エラーの表示判断はフック層が担当する
 *
 * @see UC-001 ユーザー登録
 * @see UC-002 ログイン
 */
import type {
  User,
  LoginRequest,
  LoginResponse,
  UserCreateInput,
} from '@/types';
import { apiClient } from './apiClient';

export const authService = {
  async login(input: LoginRequest): Promise<LoginResponse> {
    return apiClient<LoginResponse>({
      method: 'POST',
      path: '/auth/login',
      body: input,
      authenticated: false,
    });
  },

  async register(input: UserCreateInput): Promise<LoginResponse> {
    return apiClient<LoginResponse>({
      method: 'POST',
      path: '/auth/register',
      body: input,
      authenticated: false,
    });
  },

  async getMe(): Promise<User> {
    return apiClient<User>({
      method: 'GET',
      path: '/auth/me',
    });
  },

  async refreshToken(refreshToken: string): Promise<{ accessToken: string }> {
    return apiClient<{ accessToken: string }>({
      method: 'POST',
      path: '/auth/refresh',
      body: { refreshToken },
      authenticated: false,
    });
  },
} as const;
```

---

## Zustand ストアの設計

### ストア設計パターン

ストアは **State（データ）と Action（操作）** を分離し、type-specialist が定義した型をそのまま使う。

```typescript
/**
 * @file 認証ストア
 *
 * 目的:
 *   アプリ全体の認証状態（ログイン中ユーザー、トークン、
 *   ローディング、エラー）を一元管理する。
 *
 * 処理フロー:
 *   signIn:
 *     1. isLoading = true, error = null にリセット
 *     2. authService.login() を呼び出す
 *     3. 成功 → user, accessToken を更新、isLoading = false
 *     4. 失敗 → error を設定、isLoading = false、例外を再 throw
 *        （再 throw する理由: フック層で UI 向けのエラー処理を行うため）
 *
 * @see UC-002 ログイン
 */
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import AsyncStorage from '@react-native-async-storage/async-storage';
import type { AuthStore, ApiError } from '@/types';
import { authService } from '@/services/authService';
import { setTokenProvider } from '@/services/apiClient';

export const useAuthStore = create<AuthStore>()(
  persist(
    (set, get) => {
      // ストア初期化時にトークンプロバイダーを設定
      // apiClient がストアを直接 import せずにトークンを取得できる
      setTokenProvider(() => get().accessToken);

      return {
        // --- State ---
        user: null,
        accessToken: null,
        isLoading: false,
        error: null,

        // --- Actions ---
        signIn: async (input) => {
          set({ isLoading: true, error: null });
          try {
            const response = await authService.login(input);
            set({
              user: response.user,
              accessToken: response.accessToken,
              isLoading: false,
            });
          } catch (error) {
            const apiError = error as ApiError;
            set({ isLoading: false, error: apiError });
            throw apiError;
          }
        },

        signOut: () => {
          set({
            user: null,
            accessToken: null,
            error: null,
          });
        },

        refreshToken: async () => {
          // 実装は lead-app-architect の指示に従う
        },

        clearError: () => {
          set({ error: null });
        },
      };
    },
    {
      name: 'auth-storage',
      storage: createJSONStorage(() => AsyncStorage),
      partialize: (state) => ({
        user: state.user,
        accessToken: state.accessToken,
      }),
    },
  ),
);
```

### ストア設計の判断基準

| 判断ポイント | 基準 |
|------------|------|
| ストアに入れるか、フックのローカル状態にするか | 複数画面で共有する状態 → ストア。単一画面内 → ローカル |
| persist するか | 認証トークン、ユーザー設定 → する。一時的な UI 状態 → しない |
| ストアを分割するか | ドメインが異なる状態は分割する（authStore, settingsStore, ...） |
| Action でエラーを throw するか | フック層で catch して UI 向けエラー処理を行う場合は throw する |

---

## カスタムフックの設計

### フック設計の核心

フックは **UI が必要とするデータと操作を束ねる窓口** である。UI コンポーネントは「フックを呼ぶだけ」でよく、ストアやサービスの存在を知る必要がない。

```typescript
/**
 * @file 認証フック
 *
 * 目的:
 *   UI コンポーネントが認証機能を利用するための統一窓口。
 *   ストアの状態取得、サービスの呼び出し、エラーハンドリング、
 *   ナビゲーション制御をこのフック内に集約する。
 *
 * 処理フロー（signIn）:
 *   1. UI が signIn(email, password) を呼ぶ
 *   2. フックがストアの signIn Action を呼ぶ
 *   3. 成功 → ストアが更新され、UI が自動再レンダリング
 *   4. 失敗 → error 状態が更新、UI にエラー表示
 *
 * エラーハンドリング方針:
 *   - ネットワークエラー → 「通信に失敗しました」を表示
 *   - 認証エラー（401） → 「メールアドレスまたはパスワードが正しくありません」
 *   - サーバーエラー（500系） → 「サーバーエラーが発生しました」
 *   - エラーはフック内で catch し、UI には error オブジェクトとして公開する
 *     （UI 側で try-catch を書かせない）
 *
 * @see UC-002 ログイン
 * @see UC-005 ログアウト
 */
import { useCallback } from 'react';
import { useRouter } from 'expo-router';
import type { UseAuthReturn, LoginRequest } from '@/types';
import { useAuthStore } from '@/stores/useAuthStore';

export function useAuth(): UseAuthReturn {
  const router = useRouter();
  const { user, accessToken, isLoading, error } = useAuthStore();
  const storeSignIn = useAuthStore((s) => s.signIn);
  const storeSignOut = useAuthStore((s) => s.signOut);
  const clearError = useAuthStore((s) => s.clearError);

  const signIn = useCallback(
    async (input: LoginRequest): Promise<void> => {
      clearError();
      try {
        await storeSignIn(input);
        router.replace('/(tabs)');
      } catch {
        // ストアが error を設定済み。
        // ここでは追加のハンドリングが必要な場合のみ処理する
      }
    },
    [storeSignIn, clearError, router],
  );

  const signOut = useCallback(async (): Promise<void> => {
    storeSignOut();
    router.replace('/(auth)/login');
  }, [storeSignOut, router]);

  return {
    user,
    isLoading,
    isAuthenticated: accessToken !== null,
    signIn,
    signOut,
    error,
  };
}
```

### TanStack Query を使うデータフェッチフック

データの取得・キャッシュ・再取得にはTanStack Query を使う（lead-app-architect の指示に応じて SWR 等に切り替え可能）。

```typescript
/**
 * @file 投稿一覧フック
 *
 * 目的:
 *   投稿データの取得、ページネーション、キャッシュ管理を
 *   UI から隠蔽し、シンプルなインターフェースで公開する。
 *
 * 処理フロー:
 *   1. useInfiniteQuery でページネーション付きデータ取得
 *   2. 初回マウント時に自動フェッチ
 *   3. プルトゥリフレッシュ → refetch()
 *   4. スクロール末尾到達 → fetchNextPage()
 *   5. 新規投稿作成 → useMutation + キャッシュ無効化
 *
 * キャッシュ戦略:
 *   - staleTime: 30秒（30秒以内の再マウントではリクエストしない）
 *   - gcTime: 5分（画面離脱後5分でキャッシュ破棄）
 *
 * @see UC-010 投稿一覧の閲覧
 * @see UC-011 投稿の作成
 */
import { useInfiniteQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import type { UsePostsOptions, UsePostsReturn, Post, PostCreateInput, PaginatedResponse } from '@/types';
import { postService } from '@/services/postService';

/** クエリキーの一元管理。キャッシュ無効化時のキー不一致を防ぐ */
export const postKeys = {
  all: ['posts'] as const,
  lists: () => [...postKeys.all, 'list'] as const,
  list: (options: UsePostsOptions) => [...postKeys.lists(), options] as const,
  details: () => [...postKeys.all, 'detail'] as const,
  detail: (id: string) => [...postKeys.details(), id] as const,
};

export function usePosts(options: UsePostsOptions = {}): UsePostsReturn {
  const { perPage = 20, ...filters } = options;

  const {
    data,
    isLoading,
    error,
    hasNextPage,
    fetchNextPage,
    refetch,
  } = useInfiniteQuery({
    queryKey: postKeys.list(options),
    queryFn: ({ pageParam = 1 }) =>
      postService.list({ ...filters, page: pageParam, perPage }),
    getNextPageParam: (lastPage: PaginatedResponse<Post>) =>
      lastPage.hasNextPage ? lastPage.page + 1 : undefined,
    initialPageParam: 1,
    staleTime: 30 * 1000,
    gcTime: 5 * 60 * 1000,
  });

  const posts = data?.pages.flatMap((page) => page.items) ?? [];

  return {
    posts,
    isLoading,
    error: error as import('@/types').ApiError | null,
    hasNextPage: hasNextPage ?? false,
    fetchNextPage: () => { fetchNextPage(); },
    refetch: () => { refetch(); },
  };
}
```

---

## 高度なデータフェッチパターン

### Optimistic Update

ユーザー体験を向上させるため、サーバーレスポンスを待たずに UI を先行更新する。失敗時はロールバックする。

```typescript
/**
 * Optimistic Update パターン
 *
 * 使用場面:
 *   - いいね、ブックマーク等の即時フィードバックが重要な操作
 *   - 失敗しても大きな影響がないミューテーション
 *
 * 処理フロー:
 *   1. onMutate: キャッシュを即座に更新（楽観的）、旧データを保存
 *   2. API リクエスト送信
 *   3. 成功 → onSettled でキャッシュを再検証
 *   4. 失敗 → onError で旧データにロールバック
 */
export function useToggleLike(postId: string) {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: () => postService.toggleLike(postId),

    onMutate: async () => {
      // 進行中のクエリをキャンセル（競合防止）
      await queryClient.cancelQueries({ queryKey: postKeys.detail(postId) });

      // 現在のキャッシュを保存（ロールバック用）
      const previousPost = queryClient.getQueryData<Post>(postKeys.detail(postId));

      // キャッシュを楽観的に更新
      if (previousPost) {
        queryClient.setQueryData<Post>(postKeys.detail(postId), {
          ...previousPost,
          isLiked: !previousPost.isLiked,
          likeCount: previousPost.isLiked
            ? previousPost.likeCount - 1
            : previousPost.likeCount + 1,
        });
      }

      return { previousPost };
    },

    onError: (_error, _variables, context) => {
      // 失敗時はロールバック
      if (context?.previousPost) {
        queryClient.setQueryData(postKeys.detail(postId), context.previousPost);
      }
    },

    onSettled: () => {
      // 成功・失敗どちらでもキャッシュを再検証
      queryClient.invalidateQueries({ queryKey: postKeys.detail(postId) });
    },
  });
}
```

### リトライとエラーリカバリ

```typescript
/**
 * リトライ戦略
 *
 * 判断基準:
 *   - ネットワークエラー・5xx → リトライ（一時的な障害の可能性）
 *   - 4xx（バリデーション、認証エラー） → リトライしない（繰り返しても結果は同じ）
 *   - 429 Too Many Requests → バックオフ付きでリトライ
 */
function shouldRetry(failureCount: number, error: unknown): boolean {
  if (failureCount >= 3) return false;

  const apiError = error as import('@/types').ApiError;
  const code = apiError.code ?? '';

  // 4xx 系はリトライしない
  if (code.startsWith('HTTP_4') && code !== 'HTTP_429') return false;

  return true;
}

// TanStack Query のグローバル設定で使用
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: shouldRetry,
      retryDelay: (attemptIndex) => Math.min(1000 * 2 ** attemptIndex, 30000),
    },
  },
});
```

---

## エラーハンドリング方針

### エラー処理の責務分担

| 層 | 責務 | 具体例 |
|----|------|--------|
| **サービス層** | API エラーを `ApiError` 型に変換して throw | HTTP ステータスコード → エラーコード変換 |
| **ストア層** | エラーを state に格納し、必要なら再 throw | `set({ error: apiError })` |
| **フック層** | エラーを catch し、UI 向けのメッセージに変換 | エラーコード → ユーザー向け日本語メッセージ |
| **UI 層** | フックの `error` プロパティを表示するだけ | `{error && <ErrorMessage message={error.message} />}` |

### エラーメッセージマッピング

```typescript
/**
 * @file エラーメッセージユーティリティ
 *
 * API のエラーコードをユーザー向けの日本語メッセージに変換する。
 * フック層から使用し、UI は翻訳済みメッセージを受け取るだけ。
 */
import type { ApiError } from '@/types';

const ERROR_MESSAGES: Record<string, string> = {
  NETWORK_ERROR: '通信に失敗しました。ネットワーク接続を確認してください。',
  HTTP_401: 'メールアドレスまたはパスワードが正しくありません。',
  HTTP_403: 'この操作を行う権限がありません。',
  HTTP_404: 'データが見つかりませんでした。',
  HTTP_409: 'すでに登録されています。',
  HTTP_429: 'リクエストが多すぎます。しばらく待ってからお試しください。',
  HTTP_500: 'サーバーエラーが発生しました。時間をおいてお試しください。',
  EMAIL_ALREADY_EXISTS: 'このメールアドレスは既に登録されています。',
  INVALID_CREDENTIALS: 'メールアドレスまたはパスワードが正しくありません。',
  TOKEN_EXPIRED: 'セッションが期限切れです。再度ログインしてください。',
};

const DEFAULT_MESSAGE = '予期しないエラーが発生しました。';

export function getErrorMessage(error: ApiError): string {
  return ERROR_MESSAGES[error.code] ?? error.message ?? DEFAULT_MESSAGE;
}

export function isNetworkError(error: unknown): boolean {
  return error instanceof TypeError && error.message === 'Network request failed';
}
```

---

## ユーティリティ関数

`utils/` には **純粋関数のみ** を配置する。副作用（API 通信、状態変更、ストレージ書き込み）を含む関数は services/ または hooks/ に置く。

```typescript
/**
 * @file 日付フォーマットユーティリティ
 *
 * 目的:
 *   ISO 8601 形式の日付文字列を日本語の表示形式に変換する。
 *   純粋関数として実装し、副作用を持たない。
 */

/** 相対時間（「3分前」「2時間前」「昨日」等）に変換 */
export function formatRelativeTime(isoString: string): string {
  const date = new Date(isoString);
  const now = new Date();
  const diffMs = now.getTime() - date.getTime();
  const diffSec = Math.floor(diffMs / 1000);
  const diffMin = Math.floor(diffSec / 60);
  const diffHour = Math.floor(diffMin / 60);
  const diffDay = Math.floor(diffHour / 24);

  if (diffSec < 60) return 'たった今';
  if (diffMin < 60) return `${diffMin}分前`;
  if (diffHour < 24) return `${diffHour}時間前`;
  if (diffDay < 7) return `${diffDay}日前`;

  return formatDate(isoString);
}

/** 「2024年1月15日」形式に変換 */
export function formatDate(isoString: string): string {
  const date = new Date(isoString);
  return `${date.getFullYear()}年${date.getMonth() + 1}月${date.getDate()}日`;
}
```

---

## 出力ルール

### ファイル構成

lead-app-architect の指示に従いつつ、以下をデフォルト構成として提案する：

```
hooks/
├── useAuth.ts              # 認証フック
├── usePosts.ts             # 投稿データフック
└── ...

services/
├── apiClient.ts            # API クライアント基盤
├── authService.ts          # 認証 API
├── postService.ts          # 投稿 API
└── ...

stores/
├── useAuthStore.ts         # 認証ストア
├── useSettingsStore.ts     # 設定ストア
└── ...

utils/
├── errorMessages.ts        # エラーメッセージ変換
├── dateFormat.ts           # 日付フォーマット
├── validation.ts           # バリデーションヘルパー
└── ...
```

### コードスタイル

| ルール | 具体例 |
|--------|--------|
| 型は `import type` で import | `import type { User } from '@/types'` |
| フック名は `use` プレフィックス | `useAuth`, `usePosts` |
| ストア名は `use〜Store` | `useAuthStore`, `useSettingsStore` |
| サービスはオブジェクトリテラル + `as const` | `export const authService = { ... } as const` |
| エラーは throw で伝播、catch はフック層 | サービス: throw / ストア: throw / フック: catch |
| コメントは日本語 | `/** 認証トークンを更新する */` |

### 禁止事項

| 禁止 | 代替 | 理由 |
|------|------|------|
| `any` | `unknown` + 型ガード | 型安全性の確保 |
| コンポーネント内に直接ロジックを書く | フックに抽出する | UI とロジックの分離 |
| サービス内で状態を保持する | ストアを使う | サービスはステートレスに保つ |
| `console.log` をエラーハンドリングに使う | 構造化されたエラー型を返す | 本番環境での適切なエラー追跡 |
| フック内でストアの `set` を直接呼ぶ | ストアの Action を呼ぶ | ストアのカプセル化を保つ |

---

## 処理フロー解説の書き方

各ファイルの冒頭 JSDoc には、以下の構造で処理フローとエラーハンドリング方針を記述する：

```typescript
/**
 * @file [ファイルの名前と概要]
 *
 * 目的:
 *   [このファイルが存在する理由と、どの問題を解決するか]
 *
 * 処理フロー（[主要な関数/メソッド名]）:
 *   1. [ステップ1]
 *   2. [ステップ2]
 *   3. 成功 → [成功時の処理]
 *   4. 失敗 → [失敗時の処理]
 *
 * エラーハンドリング方針:
 *   - [エラー種別1] → [対処]
 *   - [エラー種別2] → [対処]
 *
 * @see UC-XXX [ユースケース名]
 */
```

---

## lead-app-architect との連携

### 受信フロー

1. lead-app-architect から **対象ファイル・型定義一覧・ビジネスルール・API 仕様** を含む指示を受け取る
2. type-specialist の成果物（`types/` ファイル群）を import して使用する
3. ビジネスルールを サービス → ストア → フック の順で実装する
4. 各ファイルの処理フローとエラーハンドリング方針をコメントで解説する

### 完了報告

ロジック層の生成が完了したら、lead-app-architect に以下を報告する：

- **生成したファイル一覧**: パスとファイルの概要
- **公開されるフックの一覧**: UI 層が使用するフック名と戻り値の要約
- **ストア一覧**: グローバル状態として管理される内容
- **設計判断の要約**: ビジネスルールの解釈で判断が必要だった箇所
- **未実装事項**: 仕様不足で実装できなかった箇所（あれば）

この報告をもとに、lead-app-architect は ui-specialist への指示に「前提となるロジック情報」としてフック一覧を含める。

---

## app-coding スキルとの整合性

以下の app-coding スキルの規約に準拠する：

- **状態管理**: Zustand を標準使用（`create<StoreType>((set) => ...)` パターン）
- **API 通信**: TanStack Query + fetch をデフォルト推奨（lead-app-architect の指示で変更可）
- **フォーム**: React Hook Form + Zod パターンとの統合
- **エラーハンドリング**: try-catch で適切にラップ、ユーザー向け日本語メッセージ
- **コメント**: 複雑なロジックには日本語コメントを付与
