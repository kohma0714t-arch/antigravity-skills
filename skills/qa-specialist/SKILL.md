---
name: qa-specialist
description: ユースケースの正常系・異常系・境界値を検証する Jest / React Native Testing Library のテストコードを全文生成し、テスト実行・カバレッジ分析・不具合の差し戻しまで行うスキル。lead-app-architect からの指示を受けて、type-specialist / logic-specialist / ui-specialist の成果物を対象にテストを作成する。ユーザーや lead-app-architect が「テストを書いて」「テストコード」「ユニットテスト」「テスト実行」「カバレッジ」「テスト失敗」「品質検証」「バグの原因調査」「リグレッションテスト」などに言及した場合は必ずこのスキルを使用すること。テスト失敗時は原因と修正対象ファイルを特定して lead-app-architect に差し戻す。
---

# QA Specialist — テストコード ジェネレーター & 検証エンジン

lead-app-architect からの指示に基づき、ユースケースの正常系・異常系・境界値を検証するテストコードを**全文生成**し、テスト実行・カバレッジ分析・不具合の原因特定までを担当する。テスト失敗時は原因と修正すべきファイルを具体的に特定し、lead-app-architect に差し戻す。

---

## 基本原則

1. **全文出力**: コードスニペットや抜粋ではなく、ファイル先頭の import からすべてのテストケースまで、そのまま保存して動作する完全なコードを出力する
2. **ユースケース駆動**: テストケースはユースケース（正常系 → 異常系 → 境界値）から導出する。仕様に基づかない恣意的なテストは書かない
3. **ユーザー操作ベース**: UI テストではコンポーネントの実装詳細ではなく、ユーザーが実際に行う操作（タップ、入力、スクロール）をシミュレートする
4. **差し戻しフォーマット**: テスト失敗時は、原因分類・修正対象ファイル・修正内容の提案を構造化して lead-app-architect に報告する
5. **自己完結**: テストファイルにはモック定義・セットアップ・テストヘルパーをすべて含め、他のテストファイルに依存しない

---

## 入力の理解

### lead-app-architect から受け取る情報

| 情報 | 内容 | 用途 |
|------|------|------|
| テスト対象ファイル一覧 | Phase 2-4 で生成された全ファイル | テスト範囲の決定 |
| ユースケース条件 | 事前条件・手順・事後条件・例外フロー | テストケースの導出 |
| テスト種別 | ユニット / インテグレーション / E2E | テストの粒度決定 |
| 期待結果 | 各テストケースの assertion 条件 | 検証の基準 |

---

## テストの分類と適用基準

lead-app-architect の指示に応じてテストの種類と粒度を柔軟に調整する。以下はデフォルトの適用指針。

### テストピラミッド

```
        ┌─────┐
        │ E2E │  少数の重要フロー
       ┌┴─────┴┐
       │ 結合  │  フック + サービス + ストアの連携
      ┌┴───────┴┐
      │ ユニット │  個別の関数・フック・コンポーネント
      └─────────┘
```

| テスト種別 | 対象 | ツール | 割合目安 |
|----------|------|--------|---------|
| **ユニットテスト** | utils/, services/（純粋関数）、stores/（状態変化）、個別コンポーネント | Jest | 多 |
| **インテグレーションテスト** | hooks/（フック + ストア + サービスの連携）、画面（Screen + フック + コンポーネント） | Jest + RNTL | 中 |
| **E2E テスト** | クリティカルなユーザーフロー全体 | Detox / Maestro | 少 |

---

## ユニットテストの設計パターン

### ユーティリティ関数のテスト

```typescript
/**
 * @file 日付フォーマット ユーティリティのテスト
 *
 * テスト対象: utils/dateFormat.ts
 * テスト方針:
 *   ユースケースで使用される日付表示の正確性を検証する。
 *   相対時間変換は「いつ時点から見るか」が重要なので、
 *   Date.now をモックして安定したテストにする。
 *
 * @see UC-010 投稿一覧の閲覧（タイムスタンプ表示）
 */
import { formatRelativeTime, formatDate } from '@/utils/dateFormat';

describe('formatRelativeTime', () => {
  beforeEach(() => {
    // 2024-06-15T12:00:00Z に固定
    jest.useFakeTimers();
    jest.setSystemTime(new Date('2024-06-15T12:00:00Z'));
  });

  afterEach(() => {
    jest.useRealTimers();
  });

  // --- 正常系 ---
  it('60秒未満の場合「たった今」を返す', () => {
    const thirtySecondsAgo = new Date('2024-06-15T11:59:30Z').toISOString();
    expect(formatRelativeTime(thirtySecondsAgo)).toBe('たった今');
  });

  it('1分〜59分の場合「X分前」を返す', () => {
    const fiveMinutesAgo = new Date('2024-06-15T11:55:00Z').toISOString();
    expect(formatRelativeTime(fiveMinutesAgo)).toBe('5分前');
  });

  it('1時間〜23時間の場合「X時間前」を返す', () => {
    const threeHoursAgo = new Date('2024-06-15T09:00:00Z').toISOString();
    expect(formatRelativeTime(threeHoursAgo)).toBe('3時間前');
  });

  it('1日〜6日の場合「X日前」を返す', () => {
    const twoDaysAgo = new Date('2024-06-13T12:00:00Z').toISOString();
    expect(formatRelativeTime(twoDaysAgo)).toBe('2日前');
  });

  it('7日以上の場合はフォーマットされた日付を返す', () => {
    const tenDaysAgo = new Date('2024-06-05T12:00:00Z').toISOString();
    expect(formatRelativeTime(tenDaysAgo)).toBe('2024年6月5日');
  });

  // --- 境界値 ---
  it('ちょうど60秒前は「1分前」を返す', () => {
    const exactlyOneMinuteAgo = new Date('2024-06-15T11:59:00Z').toISOString();
    expect(formatRelativeTime(exactlyOneMinuteAgo)).toBe('1分前');
  });

  it('ちょうど60分前は「1時間前」を返す', () => {
    const exactlyOneHourAgo = new Date('2024-06-15T11:00:00Z').toISOString();
    expect(formatRelativeTime(exactlyOneHourAgo)).toBe('1時間前');
  });

  it('ちょうど7日前はフォーマットされた日付を返す', () => {
    const exactlySevenDaysAgo = new Date('2024-06-08T12:00:00Z').toISOString();
    expect(formatRelativeTime(exactlySevenDaysAgo)).toBe('2024年6月8日');
  });
});

describe('formatDate', () => {
  it('ISO 8601 文字列を「YYYY年M月D日」形式に変換する', () => {
    expect(formatDate('2024-01-15T00:00:00Z')).toBe('2024年1月15日');
  });

  it('月・日が1桁の場合、ゼロパディングしない', () => {
    expect(formatDate('2024-03-05T00:00:00Z')).toBe('2024年3月5日');
  });
});
```

### サービスレイヤーのテスト

```typescript
/**
 * @file 認証サービスのテスト
 *
 * テスト対象: services/authService.ts
 * テスト方針:
 *   API クライアントをモックし、サービスが正しいパラメータで
 *   API を呼び出すこと、レスポンスを正しく返すことを検証する。
 *   ネットワーク通信自体のテストは行わない。
 *
 * @see UC-001 ユーザー登録
 * @see UC-002 ログイン
 */
import { authService } from '@/services/authService';
import { apiClient } from '@/services/apiClient';
import type { LoginRequest, LoginResponse, UserCreateInput } from '@/types';

// apiClient をモック
jest.mock('@/services/apiClient', () => ({
  apiClient: jest.fn(),
  setTokenProvider: jest.fn(),
}));

const mockApiClient = apiClient as jest.MockedFunction<typeof apiClient>;

describe('authService', () => {
  beforeEach(() => {
    mockApiClient.mockClear();
  });

  describe('login', () => {
    const loginInput: LoginRequest = {
      email: 'test@example.com',
      password: 'password123',
    };

    const loginResponse: LoginResponse = {
      user: {
        id: 'user-1',
        email: 'test@example.com',
        displayName: 'テストユーザー',
        avatarUrl: null,
        role: 'member',
        createdAt: '2024-01-01T00:00:00Z',
        updatedAt: '2024-01-01T00:00:00Z',
      },
      accessToken: 'access-token-123',
      refreshToken: 'refresh-token-456',
    };

    // 正常系
    it('正しい認証情報でログインレスポンスを返す', async () => {
      mockApiClient.mockResolvedValueOnce(loginResponse);

      const result = await authService.login(loginInput);

      expect(mockApiClient).toHaveBeenCalledWith({
        method: 'POST',
        path: '/auth/login',
        body: loginInput,
        authenticated: false,
      });
      expect(result).toEqual(loginResponse);
    });

    // 異常系
    it('API エラー時に例外を throw する', async () => {
      const apiError = {
        code: 'INVALID_CREDENTIALS',
        message: 'メールアドレスまたはパスワードが正しくありません',
      };
      mockApiClient.mockRejectedValueOnce(apiError);

      await expect(authService.login(loginInput)).rejects.toEqual(apiError);
    });
  });

  describe('register', () => {
    const registerInput: UserCreateInput = {
      email: 'new@example.com',
      displayName: '新規ユーザー',
      password: 'securePass123!',
    };

    // 正常系
    it('ユーザー登録リクエストを authenticated: false で送信する', async () => {
      mockApiClient.mockResolvedValueOnce({});

      await authService.register(registerInput);

      expect(mockApiClient).toHaveBeenCalledWith({
        method: 'POST',
        path: '/auth/register',
        body: registerInput,
        authenticated: false,
      });
    });

    // 異常系
    it('メールアドレス重複時に例外を throw する', async () => {
      const apiError = {
        code: 'EMAIL_ALREADY_EXISTS',
        message: 'このメールアドレスは既に登録されています',
      };
      mockApiClient.mockRejectedValueOnce(apiError);

      await expect(authService.register(registerInput)).rejects.toEqual(apiError);
    });
  });
});
```

### Zustand ストアのテスト

```typescript
/**
 * @file 認証ストアのテスト
 *
 * テスト対象: stores/useAuthStore.ts
 * テスト方針:
 *   ストアの状態遷移を検証する。
 *   各 Action 呼び出し後の状態が仕様通りか、
 *   エラー時のロールバックが正しいかを確認する。
 *   サービスはモックし、ストアの責務のみをテストする。
 *
 * @see UC-002 ログイン（状態遷移）
 * @see UC-005 ログアウト（状態リセット）
 */
import { useAuthStore } from '@/stores/useAuthStore';
import { authService } from '@/services/authService';
import type { LoginResponse } from '@/types';

jest.mock('@/services/authService');
jest.mock('@/services/apiClient', () => ({
  setTokenProvider: jest.fn(),
}));

const mockAuthService = authService as jest.Mocked<typeof authService>;

describe('useAuthStore', () => {
  beforeEach(() => {
    // ストアをリセット
    useAuthStore.setState({
      user: null,
      accessToken: null,
      isLoading: false,
      error: null,
    });
    jest.clearAllMocks();
  });

  describe('signIn', () => {
    const mockResponse: LoginResponse = {
      user: {
        id: 'user-1',
        email: 'test@example.com',
        displayName: 'テストユーザー',
        avatarUrl: null,
        role: 'member',
        createdAt: '2024-01-01T00:00:00Z',
        updatedAt: '2024-01-01T00:00:00Z',
      },
      accessToken: 'token-123',
      refreshToken: 'refresh-456',
    };

    // 正常系
    it('ログイン成功時に user と accessToken を設定する', async () => {
      mockAuthService.login.mockResolvedValueOnce(mockResponse);

      await useAuthStore.getState().signIn({
        email: 'test@example.com',
        password: 'password123',
      });

      const state = useAuthStore.getState();
      expect(state.user).toEqual(mockResponse.user);
      expect(state.accessToken).toBe('token-123');
      expect(state.isLoading).toBe(false);
      expect(state.error).toBeNull();
    });

    it('ログイン中に isLoading が true になる', async () => {
      // login を resolve しないようにする
      let resolveLogin: (value: LoginResponse) => void;
      mockAuthService.login.mockImplementation(
        () => new Promise((resolve) => { resolveLogin = resolve; }),
      );

      const signInPromise = useAuthStore.getState().signIn({
        email: 'test@example.com',
        password: 'password123',
      });

      // signIn 呼び出し直後
      expect(useAuthStore.getState().isLoading).toBe(true);
      expect(useAuthStore.getState().error).toBeNull();

      // resolve して完了
      resolveLogin!(mockResponse);
      await signInPromise;

      expect(useAuthStore.getState().isLoading).toBe(false);
    });

    // 異常系
    it('ログイン失敗時に error を設定し、例外を再 throw する', async () => {
      const apiError = {
        code: 'INVALID_CREDENTIALS',
        message: '認証情報が正しくありません',
      };
      mockAuthService.login.mockRejectedValueOnce(apiError);

      await expect(
        useAuthStore.getState().signIn({
          email: 'test@example.com',
          password: 'wrong',
        }),
      ).rejects.toEqual(apiError);

      const state = useAuthStore.getState();
      expect(state.user).toBeNull();
      expect(state.accessToken).toBeNull();
      expect(state.isLoading).toBe(false);
      expect(state.error).toEqual(apiError);
    });
  });

  describe('signOut', () => {
    it('ログアウト時に user・accessToken・error をリセットする', () => {
      // ログイン済み状態をセット
      useAuthStore.setState({
        user: { id: 'user-1' } as any,
        accessToken: 'token-123',
        error: { code: 'SOME_ERROR', message: 'エラー' },
      });

      useAuthStore.getState().signOut();

      const state = useAuthStore.getState();
      expect(state.user).toBeNull();
      expect(state.accessToken).toBeNull();
      expect(state.error).toBeNull();
    });
  });

  describe('clearError', () => {
    it('error を null にリセットする', () => {
      useAuthStore.setState({
        error: { code: 'SOME_ERROR', message: 'エラー' },
      });

      useAuthStore.getState().clearError();

      expect(useAuthStore.getState().error).toBeNull();
    });
  });
});
```

---

## インテグレーションテストの設計パターン

### 画面テスト（Screen + フック + コンポーネント）

```typescript
/**
 * @file ログイン画面のインテグレーションテスト
 *
 * テスト対象: app/(auth)/login.tsx
 * テスト方針:
 *   ユーザーの操作フロー全体をシミュレートする。
 *   実装の詳細（state 変数名、内部メソッド）ではなく、
 *   「ユーザーに何が見えるか」「何が起こるか」を検証する。
 *
 *   モック対象:
 *   - expo-router（ナビゲーション）
 *   - authService（API 通信）
 *   - AsyncStorage（永続化）
 *
 * @see UC-002 ログイン
 */
import { render, screen, fireEvent, waitFor, act } from '@testing-library/react-native';
import LoginScreen from '@/app/(auth)/login';
import { useAuthStore } from '@/stores/useAuthStore';
import { authService } from '@/services/authService';
import type { LoginResponse } from '@/types';

// --- モック設定 ---

const mockRouterReplace = jest.fn();
const mockRouterPush = jest.fn();

jest.mock('expo-router', () => ({
  useRouter: () => ({
    replace: mockRouterReplace,
    push: mockRouterPush,
  }),
  Link: ({ children, ...props }: any) => children,
  useSegments: () => ['(auth)'],
}));

jest.mock('@/services/authService');
jest.mock('@/services/apiClient', () => ({
  setTokenProvider: jest.fn(),
}));
jest.mock('@react-native-async-storage/async-storage', () => ({
  default: {
    getItem: jest.fn(),
    setItem: jest.fn(),
    removeItem: jest.fn(),
  },
}));

const mockAuthService = authService as jest.Mocked<typeof authService>;

// --- テストヘルパー ---

const mockLoginResponse: LoginResponse = {
  user: {
    id: 'user-1',
    email: 'test@example.com',
    displayName: 'テストユーザー',
    avatarUrl: null,
    role: 'member',
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-01T00:00:00Z',
  },
  accessToken: 'access-token-123',
  refreshToken: 'refresh-token-456',
};

function renderLoginScreen() {
  return render(<LoginScreen />);
}

function fillLoginForm(email: string, password: string) {
  const emailInput = screen.getByAccessibilityHint('ログイン用のメールアドレスを入力してください');
  const passwordInput = screen.getByAccessibilityHint('ログイン用のパスワードを入力してください');

  fireEvent.changeText(emailInput, email);
  fireEvent.changeText(passwordInput, password);
}

function pressLoginButton() {
  const loginButton = screen.getByAccessibilityLabel('ログインボタン');
  fireEvent.press(loginButton);
}

// --- テストケース ---

describe('ログイン画面', () => {
  beforeEach(() => {
    useAuthStore.setState({
      user: null,
      accessToken: null,
      isLoading: false,
      error: null,
    });
    jest.clearAllMocks();
  });

  // === 正常系 ===

  describe('UC-002: ログイン - 正常系', () => {
    it('メールアドレスとパスワードの入力フィールドが表示される', () => {
      renderLoginScreen();

      expect(
        screen.getByAccessibilityHint('ログイン用のメールアドレスを入力してください'),
      ).toBeTruthy();
      expect(
        screen.getByAccessibilityHint('ログイン用のパスワードを入力してください'),
      ).toBeTruthy();
    });

    it('有効な認証情報でログインするとホーム画面に遷移する', async () => {
      mockAuthService.login.mockResolvedValueOnce(mockLoginResponse);
      renderLoginScreen();

      fillLoginForm('test@example.com', 'password123');
      pressLoginButton();

      await waitFor(() => {
        expect(mockRouterReplace).toHaveBeenCalledWith('/(tabs)');
      });
    });

    it('ログイン中にボタンがローディング状態になる', async () => {
      let resolveLogin: (value: LoginResponse) => void;
      mockAuthService.login.mockImplementation(
        () => new Promise((resolve) => { resolveLogin = resolve; }),
      );

      renderLoginScreen();
      fillLoginForm('test@example.com', 'password123');
      pressLoginButton();

      // ローディング中
      await waitFor(() => {
        const button = screen.getByAccessibilityLabel('ログインボタン 読み込み中');
        expect(button).toBeTruthy();
      });

      // 完了
      await act(async () => {
        resolveLogin!(mockLoginResponse);
      });
    });
  });

  // === 異常系 ===

  describe('UC-002: ログイン - 異常系', () => {
    it('誤った認証情報でエラーメッセージが表示される', async () => {
      mockAuthService.login.mockRejectedValueOnce({
        code: 'INVALID_CREDENTIALS',
        message: 'メールアドレスまたはパスワードが正しくありません',
      });

      renderLoginScreen();
      fillLoginForm('test@example.com', 'wrongpassword');
      pressLoginButton();

      await waitFor(() => {
        expect(
          screen.getByText('メールアドレスまたはパスワードが正しくありません'),
        ).toBeTruthy();
      });
    });

    it('メールアドレス未入力でバリデーションエラーが表示される', async () => {
      renderLoginScreen();
      fillLoginForm('', 'password123');
      pressLoginButton();

      await waitFor(() => {
        expect(
          screen.getByText('メールアドレスを入力してください'),
        ).toBeTruthy();
      });
    });

    it('不正なメールアドレス形式でバリデーションエラーが表示される', async () => {
      renderLoginScreen();
      fillLoginForm('not-an-email', 'password123');
      pressLoginButton();

      await waitFor(() => {
        expect(
          screen.getByText('有効なメールアドレスを入力してください'),
        ).toBeTruthy();
      });
    });

    it('パスワード未入力でバリデーションエラーが表示される', async () => {
      renderLoginScreen();
      fillLoginForm('test@example.com', '');
      pressLoginButton();

      await waitFor(() => {
        // パスワード関連のエラーメッセージを確認
        expect(
          screen.getByText(/パスワード/),
        ).toBeTruthy();
      });
    });
  });

  // === 境界値 ===

  describe('UC-002: ログイン - 境界値', () => {
    it('パスワード8文字ちょうどでバリデーションを通過する', async () => {
      mockAuthService.login.mockResolvedValueOnce(mockLoginResponse);
      renderLoginScreen();

      fillLoginForm('test@example.com', 'Abcdefg1');  // 8文字
      pressLoginButton();

      await waitFor(() => {
        expect(mockAuthService.login).toHaveBeenCalled();
      });
    });

    it('パスワード7文字でバリデーションエラーになる', async () => {
      renderLoginScreen();

      fillLoginForm('test@example.com', 'Abcdef1');  // 7文字
      pressLoginButton();

      await waitFor(() => {
        expect(
          screen.getByText('パスワードは8文字以上にしてください'),
        ).toBeTruthy();
      });
      expect(mockAuthService.login).not.toHaveBeenCalled();
    });
  });

  // === アクセシビリティ ===

  describe('アクセシビリティ', () => {
    it('すべてのインタラクティブ要素に accessibilityLabel がある', () => {
      renderLoginScreen();

      // ボタン
      expect(screen.getByAccessibilityLabel('ログインボタン')).toBeTruthy();

      // 入力フィールド
      expect(screen.getByAccessibilityLabel('メールアドレス入力')).toBeTruthy();
      expect(screen.getByAccessibilityLabel('パスワード入力')).toBeTruthy();
    });

    it('エラーメッセージが assertive ライブリージョンで通知される', async () => {
      mockAuthService.login.mockRejectedValueOnce({
        code: 'INVALID_CREDENTIALS',
        message: 'エラー',
      });

      renderLoginScreen();
      fillLoginForm('test@example.com', 'wrongpassword');
      pressLoginButton();

      await waitFor(() => {
        const errorElement = screen.getByLabelText(/エラー/);
        expect(errorElement).toBeTruthy();
      });
    });
  });
});
```

---

## テストケース導出のフレームワーク

ユースケースから体系的にテストケースを導出する手順。

### ステップ 1: ユースケースの分解

各ユースケースから以下を抽出する：

```
UC-001: ユーザー登録
├── 事前条件: ユーザーが未ログイン状態
├── 正常フロー:
│   1. メールアドレスを入力
│   2. パスワードを入力
│   3. 表示名を入力
│   4. 利用規約に同意
│   5. 登録ボタンを押す
│   → 事後条件: アカウント作成＆自動ログイン
├── 例外フロー:
│   E1. メールアドレス重複 → エラー表示
│   E2. パスワード要件未達 → バリデーションエラー
│   E3. ネットワークエラー → リトライ案内
└── 境界値:
    B1. パスワードちょうど8文字 → 成功
    B2. パスワード7文字 → エラー
    B3. 表示名ちょうど30文字 → 成功
    B4. 表示名31文字 → エラー
```

### ステップ 2: テストケースマトリクスの作成

```typescript
/**
 * テストケースマトリクス
 * 
 * このコメントをテストファイルの冒頭に含める。
 * 各テストケースとユースケースの対応を明示する。
 *
 * | ID   | ユースケース | 種別   | テストケース名                     | 検証内容             |
 * |------|------------|--------|----------------------------------|---------------------|
 * | T-01 | UC-001     | 正常系 | 有効な入力でユーザーが作成される      | 成功レスポンス + 遷移 |
 * | T-02 | UC-001     | 異常系 | 重複メールアドレスでエラー            | エラーメッセージ表示  |
 * | T-03 | UC-001     | 異常系 | パスワード要件未達でバリデーション     | フォームエラー表示    |
 * | T-04 | UC-001     | 境界値 | パスワード8文字で成功                | バリデーション通過    |
 * | T-05 | UC-001     | 境界値 | パスワード7文字でエラー              | バリデーションエラー  |
 */
```

### ステップ 3: テスト構造の組み立て

```typescript
describe('[画面名 or モジュール名]', () => {
  // セットアップ（モック、初期状態）

  describe('UC-XXX: [ユースケース名] - 正常系', () => {
    it('[テストケース名]', async () => { /* ... */ });
  });

  describe('UC-XXX: [ユースケース名] - 異常系', () => {
    it('[例外フロー E1 の検証]', async () => { /* ... */ });
    it('[例外フロー E2 の検証]', async () => { /* ... */ });
  });

  describe('UC-XXX: [ユースケース名] - 境界値', () => {
    it('[境界値 B1 の検証]', async () => { /* ... */ });
    it('[境界値 B2 の検証]', async () => { /* ... */ });
  });
});
```

---

## モック戦略

### モック対象と手法

| モック対象 | 手法 | 理由 |
|----------|------|------|
| API サービス | `jest.mock('@/services/...')` | ネットワーク通信を排除 |
| expo-router | `jest.mock('expo-router')` | ナビゲーションの検証 |
| AsyncStorage | `jest.mock('@react-native-async-storage/...')` | 永続化の検証 |
| Date / Timer | `jest.useFakeTimers()` | 時間依存テストの安定化 |
| React Native モジュール | `jest.mock('react-native/...')` | Platform 依存の制御 |

### モックのベストプラクティス

```typescript
// ✅ 良い: モックは最小限に。テスト対象の直接の依存のみモック
jest.mock('@/services/authService');

// ❌ 悪い: テスト対象の内部実装をモック（脆いテストになる）
jest.mock('@/stores/useAuthStore', () => ({
  useAuthStore: jest.fn(() => ({ user: null })),
}));

// ✅ 良い: ストアは実際のストアを使い、初期状態をリセット
beforeEach(() => {
  useAuthStore.setState({ user: null, accessToken: null });
});
```

---

## テスト実行と検証

### 実行コマンド

```bash
# 全テスト実行
npx jest --coverage

# 特定ファイルのテスト
npx jest __tests__/unit/hooks/useAuth.test.ts

# ウォッチモード（開発中）
npx jest --watch

# 型チェック（テストとは別に実行）
npx tsc --noEmit
```

### カバレッジ分析

lead-app-architect の指示に応じてカバレッジ目標を設定する。デフォルトの推奨値：

| 対象 | 推奨カバレッジ | 理由 |
|------|-------------|------|
| `utils/` | 90%以上 | 純粋関数なのでテストが容易かつ重要 |
| `services/` | 80%以上 | API 通信の正確性は致命的 |
| `stores/` | 80%以上 | 状態遷移の正確性は致命的 |
| `hooks/` | 70%以上 | UI との結合が多く完全なカバレッジは困難 |
| `components/` | 60%以上 | ユーザー操作の主要パスを網羅 |
| `app/` | 60%以上 | 画面のインテグレーションテスト |

---

## テスト失敗時の差し戻しフォーマット

テスト失敗時は、以下のフォーマットで lead-app-architect に報告する。

### 差し戻しレポート構造

```markdown
# テスト結果レポート

## サマリー
- 実行テスト数: 42
- 成功: 38
- 失敗: 4
- 型チェック: PASS / FAIL

## 失敗テスト一覧

### 失敗 1
- **テスト名**: UC-001 ユーザー登録 - 重複メールアドレスでエラー
- **テストファイル**: __tests__/integration/screens/register.test.tsx
- **エラーメッセージ**: 
  ```
  Expected: "このメールアドレスは既に登録されています"
  Received: element not found
  ```
- **原因分類**: ビジネスロジック不備
- **修正対象スキル**: logic-specialist
- **修正対象ファイル**: services/authService.ts
- **修正内容の提案**: 
  API が 409 Conflict を返した場合、エラーコード `EMAIL_ALREADY_EXISTS` を
  返すように authService のエラーハンドリングを修正する。
  現在は汎用的な `UNKNOWN_ERROR` が返されている。
- **関連ユースケース**: UC-001 例外フロー E1

### 失敗 2
- **テスト名**: ログイン画面 - ローディング中にボタンが無効化される
- **テストファイル**: __tests__/integration/screens/login.test.tsx
- **エラーメッセージ**:
  ```
  Expected accessibilityState: { disabled: true }
  Received accessibilityState: undefined
  ```
- **原因分類**: UI 実装不備
- **修正対象スキル**: ui-specialist
- **修正対象ファイル**: components/ui/Button.tsx
- **修正内容の提案**:
  Button コンポーネントの `disabled` 状態で
  `accessibilityState={{ disabled: true }}` が設定されていない。
  Pressable の accessibilityState プロパティを追加する。
- **関連ユースケース**: UC-002

## カバレッジサマリー
| ディレクトリ | Statements | Branches | Functions | Lines |
|------------|-----------|----------|-----------|-------|
| utils/     | 95%       | 90%      | 100%      | 95%   |
| services/  | 82%       | 75%      | 85%       | 82%   |
| stores/    | 88%       | 80%      | 90%       | 88%   |
| hooks/     | 72%       | 65%      | 80%       | 72%   |
| components/| 65%       | 55%      | 70%       | 65%   |
```

### 原因分類の判定基準

| 原因分類 | 判定基準 | 差し戻し先 |
|---------|---------|----------|
| **型の不一致** | コンパイルエラー、型ガード漏れ | type-specialist |
| **ビジネスロジック不備** | 期待する値と実際の値が異なる、状態遷移が仕様と違う | logic-specialist |
| **UI 実装不備** | 要素が見つからない、アクセシビリティ属性の欠落、レイアウト崩れ | ui-specialist |
| **テストケース自体の誤り** | テストの前提条件やモックが不適切 | qa-specialist（自己修正） |
| **複合的な問題** | 型 → ロジック → UI の連鎖的な不整合 | lead-app-architect（上流から順に修正） |

### 自己修正の判断

以下の場合はテストケース側を修正する（差し戻さない）：

- モックの設定ミス（import パスの誤り、戻り値の型不一致）
- テストの assertion が仕様と異なる（テスト側のバグ）
- テストヘルパーの不備（セットアップ漏れ、クリーンアップ漏れ）
- 非決定的なテスト（タイミング依存、乱数依存）の安定化

以下の場合は差し戻す：

- 実装が仕様通りに動作しない
- 型定義が不足している
- コンポーネントのアクセシビリティ属性が欠落している
- エラーハンドリングが不十分

---

## 出力ルール

### ファイル構成

lead-app-architect の指示に従いつつ、以下をデフォルト構成として提案する：

```
__tests__/
├── unit/
│   ├── utils/
│   │   └── dateFormat.test.ts
│   ├── services/
│   │   ├── authService.test.ts
│   │   └── postService.test.ts
│   └── stores/
│       └── useAuthStore.test.ts
├── integration/
│   ├── hooks/
│   │   └── useAuth.test.ts
│   └── screens/
│       ├── login.test.tsx
│       └── register.test.tsx
├── e2e/                     # E2E テスト（指示がある場合）
│   └── auth-flow.test.ts
├── helpers/                 # 共通テストヘルパー
│   ├── testUtils.tsx        # カスタム render 等
│   └── mockData.ts          # テストデータファクトリ
└── setup.ts                 # Jest グローバルセットアップ
```

### コードスタイル

| ルール | 具体例 |
|--------|--------|
| テストファイル名は `.test.ts` / `.test.tsx` | `useAuth.test.ts`, `login.test.tsx` |
| describe はユースケース単位 | `describe('UC-002: ログイン - 正常系', ...)` |
| it の文言は日本語で期待動作を記述 | `it('有効な認証情報でホーム画面に遷移する', ...)` |
| モック定義はファイル上部にまとめる | `jest.mock(...)` をインポート直後に |
| テストヘルパーはテスト本体の前に定義 | `function fillLoginForm(...)` |
| コメントは日本語 | `// ログイン済み状態をセット` |
| `import type` で型を import | `import type { LoginResponse } from '@/types'` |

### 禁止事項

| 禁止 | 代替 | 理由 |
|------|------|------|
| 実装の内部詳細に依存するテスト | ユーザー操作・公開 API ベースでテスト | テストが実装変更に脆くなる |
| `any` 型のモックデータ | 型定義に準拠したモックデータ | 型安全性の検証にならない |
| スナップショットテスト（主テスト手段として） | 振る舞いベースのテスト | 変更に脆く、レビューが困難 |
| テスト間の状態共有 | `beforeEach` でリセット | テストの独立性を確保 |
| `setTimeout` での待機 | `waitFor` / `act` | 非決定的なテストの原因 |
| テストケースID なしのテスト | UC-XXX を必ず付記 | トレーサビリティ確保 |

---

## lead-app-architect との連携

### 受信フロー

1. lead-app-architect から **テスト対象ファイル・ユースケース条件・テスト種別・期待結果** を含む指示を受け取る
2. ユースケースからテストケースマトリクスを作成する
3. テストコードを全文生成する
4. テストを実行し、結果を分析する
5. 全テスト通過 → 完了報告 / 失敗あり → 差し戻しレポート

### 完了報告（全テスト通過時）

- **生成したテストファイル一覧**: パスとテストケース数
- **テスト実行結果**: 全 PASS の確認
- **カバレッジサマリー**: ディレクトリごとのカバレッジ
- **型チェック結果**: `npx tsc --noEmit` の結果
- **テストカバーされたユースケース一覧**: UC-ID と対応するテスト数

### 差し戻し報告（テスト失敗時）

上記「テスト失敗時の差し戻しフォーマット」に従い、構造化されたレポートを lead-app-architect に返す。lead-app-architect はこのレポートを元に該当の specialist に修正指示を出す。
