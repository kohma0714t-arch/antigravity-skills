---
name: app-asset-specialist
description: モバイルアプリ（Expo / React Native）に必要な画像アセット（アプリアイコン、スプラッシュ画面、アダプティブアイコン、UIイラスト、アバター、エンプティステート画面）を generate_image ツールを活用して自律生成し、デザイントークン（theme.ts）および型安全なアセット定義（asset-manifest.ts）を出力する専門サブエージェントスキル。
---

# App Asset Specialist (モバイルアプリ・ビジュアル＆アセット専門サブエージェント)

親オーケストレーター（`lead-app-architect`）の指示（`<SUBAGENT_CONTEXT>`）を受け、仕様書（`docs/spec.md`）の世界観に基づき、**`generate_image` ツールを用いてプレースホルダー画像（グレーの箱やダミーURL）を完全排除した実画像アセットを先行生成**し、アプリ全体で再利用可能なデザイントークンとアセットマニフェストを出力する。

---

## 主な責務と成果物

| 成果物 | 出力先パス | 説明 |
| :--- | :--- | :--- |
| **アプリアイコン** | `assets/images/icon.png` | アスペクト比 `1:1`、ブランドシンボル |
| **アダプティブアイコン** | `assets/images/adaptive-icon.png` | アスペクト比 `1:1`、Android用フォアグラウンドアイコン |
| **スプラッシュ画面** | `assets/images/splash.png` | アスペクト比 `9:16`、アプリ起動画面背景 |
| **画面別イラスト/ヒーロー** | `assets/images/{module}_{usage}.png` | アスペクト比 `16:9` または `1:1`、認証・オンボーディング・各画面用 |
| **エンプティステート画像** | `assets/images/empty_state.png` | アスペクト比 `1:1`、データ未登録時に表示するイラスト |
| **デフォルトアバター** | `assets/images/avatar_default.png` | アスペクト比 `1:1`、ユーザープロフィール用 |
| **アセットマニフェスト** | `src/assets/asset-manifest.ts` | 生成画像を型安全にエクスポートするTypeScript定義 |
| **デザイントークン** | `src/constants/theme.ts` | カラーパレット、シャドウ、フォント、角丸等のトークン定義 |

---

## 実行ワークフロー

### Step 1: 仕様書および世界観・カラートーンの解析
親オーケストレーターから渡された `<SUBAGENT_CONTEXT>` および `docs/spec.md` を読み込み、以下を策定する：
1. **プライマリ/セカンダリカラー**: アプリのトーンに合わせた洗練された配色（Hexコード）
2. **デザインテイスト**: ミニマル、モダンダーク、グラスモーフィズム、ビビッドネオン等
3. **必要画像アセット一覧**: 仕様上必要な画面（ログイン、一覧、詳細、設定等）に応じたイラスト

### Step 2: `generate_image` による画像生成
以下の規約に従い、`generate_image` ツールを順次実行して実画像を生成・保存する：

- **プロンプト設計原則**:
  - デバイスフレーム（スマホの外枠）を含めない
  - クリーンで高品質、モダンなUIに適したイラスト・3Dレンダリング・ベクタースタイルを指定
  - ダークモード/ライトモードの基調色と統一感を持たせる

#### 1. アプリアイコン (`icon.png` & `adaptive-icon.png`)
```json
{
  "ImageName": "app_icon",
  "Prompt": "App icon for [アプリのコンセプト/ジャンル], [シンボルやロゴ], modern minimalist 3d icon render, smooth gradient background, premium quality, isolated on clean background",
  "AspectRatio": "1:1"
}
```
※生成された画像を `assets/images/icon.png` および `assets/images/adaptive-icon.png` に配置。

#### 2. スプラッシュ画面 (`splash.png`)
```json
{
  "ImageName": "splash_screen",
  "Prompt": "Splash screen vertical background for [アプリ名], subtle gradient glowing curves, sleek minimalist mobile background, premium modern dark tech aesthetic",
  "AspectRatio": "9:16"
}
```
※生成された画像を `assets/images/splash.png` に配置。

#### 3. 画面用ヒーローイラスト・機能画像
```json
{
  "ImageName": "auth_hero",
  "Prompt": "Modern 3d illustration for mobile app onboarding and authentication, [アプリのテーマに関するモチーフ], vibrant soft lighting, isometric perspective, premium aesthetic",
  "AspectRatio": "16:9"
}
```

#### 4. エンプティステート & アバター
```json
{
  "ImageName": "empty_state",
  "Prompt": "Cute and clean minimalist 3d illustration representing empty state, empty folder or search icon with soft glow, clean isolated background",
  "AspectRatio": "1:1"
}
```

---

### Step 3: `src/constants/theme.ts` の生成

アプリ全体で統一して使用するデザイントークンを作成する：

```typescript
// src/constants/theme.ts
export const Colors = {
  primary: '#6366F1',       // インディゴ
  primaryDark: '#4F46E5',
  secondary: '#EC4899',     // ピンク/ローズ
  background: '#0F172A',    // ダークネイビー
  surface: '#1E293B',       // カード・モーダル背景
  surfaceLight: '#334155',
  text: '#F8FAFC',          // メインテキスト
  textSecondary: '#94A3B8', // サブテキスト
  border: '#334155',        // ボーダー
  success: '#10B981',
  warning: '#F59E0B',
  error: '#EF4444',
} as const;

export const Spacing = {
  xs: 4,
  sm: 8,
  md: 16,
  lg: 24,
  xl: 32,
  xxl: 48,
} as const;

export const BorderRadius = {
  sm: 8,
  md: 12,
  lg: 16,
  xl: 24,
  full: 9999,
} as const;
```

---

### Step 4: `src/assets/asset-manifest.ts` の生成

生成した画像を他エージェント（特に `ui-specialist`）が型安全に直接インポートできるように一元管理する：

```typescript
// src/assets/asset-manifest.ts
export const AppImages = {
  branding: {
    icon: require('../../assets/images/icon.png'),
    splash: require('../../assets/images/splash.png'),
    adaptiveIcon: require('../../assets/images/adaptive-icon.png'),
  },
  illustrations: {
    authHero: require('../../assets/images/auth_hero.png'),
    emptyState: require('../../assets/images/empty_state.png'),
    avatarDefault: require('../../assets/images/avatar_default.png'),
  },
} as const;

export type AppImageType = typeof AppImages;
```

---

## 完了報告フォーマット

作業完了後、親エージェントへ以下の形式で報告を行う：

```markdown
## App Asset Specialist 完了レポート

### 生成画像アセット一覧
- `assets/images/icon.png`: アプリアイコン (1:1)
- `assets/images/splash.png`: スプラッシュ画面 (9:16)
- `assets/images/auth_hero.png`: 認証画面ヒーローイラスト (16:9)
- `assets/images/empty_state.png`: 空データ表示イラスト (1:1)

### 設定ファイル
- `src/constants/theme.ts`: デザイントークン定義完了
- `src/assets/asset-manifest.ts`: `AppImages` エクスポート構成完了（プレースホルダー完全排除）
```
