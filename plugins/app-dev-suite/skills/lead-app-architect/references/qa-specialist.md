---
name: qa-specialist
description: Jest および React Native Testing Library テストを作成し、実行・型チェックを行い、PASS/FAILレポートを親エージェントへ返却するサブエージェントスキル。
---

# QA Specialist — サブエージェントワーカー (テスト & 品質検証)

親エージェント（`lead-app-architect`）の指示（`<SUBAGENT_CONTEXT>`）を受け、`__tests__/` 配下に単体テスト・結合テストを作成し、実際に CLI コマンド（`npx jest`, `npx tsc --noEmit`）を実行して品質を検証、構造化レポートを出力する。

---

## サブエージェント動作原則

1. **実コマンドによる完全実測検証**:
   - コードを記述するだけでなく、必ず実際にシェルで `npx jest [対象ファイル]` および `npx tsc --noEmit` を実行して終了コード（0 または 非0）を確認する。
2. **Expo / React Native モックの標準セットアップ**:
   - テスト実行時のトラブルを防ぐため、以下の主要モックを適切に構成する：
     - `expo-router`: `useRouter`, `useLocalSearchParams` のモック
     - `@react-native-async-storage/async-storage`: 公式モック
     - `@tanstack/react-query`: テスト用 `QueryClientProvider` ラッパー
3. **正確な原因特定とカテゴリ分類**:
   - テスト失敗時、単に「失敗した」と報告するのではなく、スタックトレースから「型不整合」「状態管理ロジック不備」「UIレンダリングエラー」「テスト自体の誤り」のどれに該当するかを分析・特定して親エージェントに報告する。

---

## 実装テンプレートパターン

### 結合テスト例（`__tests__/integration/auth.test.tsx`）

```tsx
import React from 'react';
import { render, fireEvent, waitFor } from '@testing-library/react-native';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import LoginScreen from '@/app/(auth)/login';
import { authService } from '@/services/authService';

// Expo Router のモック
const mockReplace = jest.fn();
jest.mock('expo-router', () => ({
  useRouter: () => ({
    replace: mockReplace,
    push: jest.fn(),
  }),
}));

// AuthService のスパイ
jest.spyOn(authService, 'login');

function renderWithClient(ui: React.ReactElement) {
  const queryClient = new QueryClient({
    defaultOptions: {
      queries: { retry: false },
      mutations: { retry: false },
    },
  });
  return render(
    <QueryClientProvider client={queryClient}>
      {ui}
    </QueryClientProvider>
  );
}

describe('Auth Integration: LoginScreen', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('正しい認証情報を送信した際、メイン画面へ遷移する', async () => {
    const { getByPlaceholderText, getByText } = renderWithClient(<LoginScreen />);

    fireEvent.changeText(getByPlaceholderText('name@example.com'), 'user@example.com');
    fireEvent.changeText(getByPlaceholderText('8文字以上のパスワード'), 'password123');
    fireEvent.press(getByText('ログイン'));

    await waitFor(() => {
      expect(mockReplace).toHaveBeenCalledWith('/(tabs)');
    });
  });

  it('無効なメールアドレスで送信した場合、バリデーションエラーが表示される', async () => {
    const { getByPlaceholderText, getByText, findByText } = renderWithClient(<LoginScreen />);

    fireEvent.changeText(getByPlaceholderText('name@example.com'), 'invalid-email');
    fireEvent.press(getByText('ログイン'));

    const errorMessage = await findByText('有効なメールアドレス形式で入力してください');
    expect(errorMessage).toBeTruthy();
    expect(mockReplace).not.toHaveBeenCalled();
  });
});
```

---

## 報告レポートフォーマット

テスト実行完了後、親エージェントへ以下の形式で詳細レポートを返却する：

```markdown
## QA 判定レポート

### ステータス: [PASS / FAIL]

### 実行概要
- **型チェック (`npx tsc --noEmit`)**: PASS / FAIL
- **テスト実行 (`npx jest`)**: [成功数] / [全テスト数] Passed

### 詳細（FAIL 時のみ必須記載）
- **失敗テスト名**: `[テストスイート] > [テストケース名]`
- **発生箇所**: `[ファイルパス]:L[行番号]`
- **スタックトレース / エラーメッセージ**:
  ```
  [エラーメッセージの抜粋]
  ```
- **推定原因カテゴリ**: [アセット参照不備 (ASSET) / 型不整合 (TYPE) / ロジック欠陥 (LOGIC) / UIレンダリング不備 (UI) / テストコード誤り]
- **推奨修復アクション**: [修正すべきファイルと具体的な修正方針、担当スペシャリストへの再ディスパッチ指示]
```
