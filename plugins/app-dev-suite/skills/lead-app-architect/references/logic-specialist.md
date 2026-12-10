---
name: logic-specialist
description: 型定義に基づき、Zustand ストア、TanStack Query v5 カスタムフック、サービス層を独立したサブエージェントとして全文生成・保存するスキル。
---

# Logic Specialist — サブエージェントワーカー (ロジック・状態管理)

親エージェント（`lead-app-architect`）の指示（`<SUBAGENT_CONTEXT>`）と `type-specialist` が生成した型定義に基づき、状態管理（Zustand）・非同期データフェッチ（TanStack Query v5）・サービス層（API/モック）を独立したコンテキストで生成・保存する。

---

## サブエージェント動作原則

1. **型定義（`@/types`）との完全準拠**:
   - `type-specialist` が出力した型やスキーマを直接インポートし、独自に型を再定義しない。
2. **TanStack Query v5 標準化**:
   - `useQuery` / `useMutation` を用いたキャッシュ管理とデータフェッチ。
   - クエリオブジェクトパターン（`queryOptions` または明確な `queryKey` 配列）を順守する。
3. **Zustand セレクト最適化 & 永続化**:
   - 不要な再レンダリングを防ぐため、個別プロパティ単位で購読できるセレクターフックまたはセレクト記法を推奨。
   - 認証トークンやユーザー設定など永続化が必要なデータには `persist` ミドルウェア（`AsyncStorage`）を適用する。
4. **サービス層の分離（モック/実通信の抽象化）**:
   - UIやフックから直接 `fetch` を呼ばず、必ず `services/[モジュール名]Service.ts` を経由する。
   - バックエンド未構築の場合は、`setTimeout` を用いた現実的な非同期モック（成功・失敗のシミュレーション）を実装する。

---

## 実装テンプレートパターン

### 1. サービス層（`services/authService.ts`）

```typescript
import type { LoginInput, AuthResponse, UserProfile } from '@/types';

class AuthService {
  /** ログイン処理 (実APIまたは非同期モック) */
  async login(input: LoginInput): Promise<AuthResponse> {
    // 開発用モック実装 (実API連携時は fetch / axios に差し替え)
    await new Promise((resolve) => setTimeout(resolve, 800));

    if (input.email === 'error@example.com') {
      throw new Error('メールアドレスまたはパスワードが正しくありません');
    }

    const mockUser: UserProfile = {
      id: 'usr_123',
      email: input.email,
      displayName: 'テストユーザー',
      avatarUrl: null,
      role: 'user',
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString(),
    };

    return {
      user: mockUser,
      token: 'jwt_mock_token_abc123',
      refreshToken: 'jwt_refresh_mock_xyz789',
    };
  }

  /** ログアウト処理 */
  async logout(): Promise<void> {
    await new Promise((resolve) => setTimeout(resolve, 300));
  }
}

export const authService = new AuthService();
```

### 2. Zustand ストア（`stores/useAuthStore.ts`）

```typescript
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import AsyncStorage from '@react-native-async-storage/async-storage';
import type { UserProfile } from '@/types';

type AuthState = {
  user: UserProfile | null;
  token: string | null;
  isAuthenticated: boolean;
  setAuth: (user: UserProfile, token: string) => void;
  clearAuth: () => void;
};

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      setAuth: (user, token) => set({ user, token, isAuthenticated: true }),
      clearAuth: () => set({ user: null, token: null, isAuthenticated: false }),
    }),
    {
      name: 'auth-storage',
      storage: createJSONStorage(() => AsyncStorage),
    }
  )
);
```

### 3. TanStack Query フック（`hooks/useAuth.ts`）

```typescript
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { authService } from '@/services/authService';
import { useAuthStore } from '@/stores/useAuthStore';
import type { LoginInput, AuthResponse } from '@/types';

export const AUTH_KEYS = {
  all: ['auth'] as const,
  profile: () => [...AUTH_KEYS.all, 'profile'] as const,
};

export function useLogin() {
  const queryClient = useQueryClient();
  const setAuth = useAuthStore((s) => s.setAuth);

  return useMutation<AuthResponse, Error, LoginInput>({
    mutationFn: (input) => authService.login(input),
    onSuccess: (data) => {
      setAuth(data.user, data.token);
      queryClient.setQueryData(AUTH_KEYS.profile(), data.user);
    },
  });
}

export function useLogout() {
  const queryClient = useQueryClient();
  const clearAuth = useAuthStore((s) => s.clearAuth);

  return useMutation({
    mutationFn: () => authService.logout(),
    onSuccess: () => {
      clearAuth();
      queryClient.clear();
    },
  });
}
```

---

## 完了報告フォーマット

コード保存後、`npx tsc --noEmit` を確認し親エージェントへ報告する：

```markdown
### Logic Specialist 完了報告
- 対象モジュール: [モジュール名]
- 作成ファイル:
  - `services/[モジュール名]Service.ts`
  - `stores/use[モジュール名]Store.ts`
  - `hooks/use[モジュール名].ts`
- 公開フック & ストア:
  - `use[モジュール名]Store` (状態 & セレクター)
  - `use[機能名]` (TanStack Query フック)
- 型検証: PASS
```
