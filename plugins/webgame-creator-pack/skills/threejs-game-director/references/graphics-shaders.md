# Three.js グラフィックス＆ライティング仕様書

## 1. ライティング設計（リッチ＆軽量のバランス）
モバイルブラウザでも安定動作するライティング構成：
- **DirectionalLight (太陽光)**: シャドウマップ対応（解像度 1024x1024 または 2048x2048）。`cascade shadow` またはカメラ追従型シャドウフラスタムを設定。
- **AmbientLight / HemisphereLight (環境光)**: 空の色と地面の照り返しを表現。影の真っ黒化を防止。
- **PointLight / SpotLight**: 重要なオブジェクト周辺に限定（最大2〜3個）。多用するとドローコールとシェーダー計算が激増するため注意。

---

## 2. マテリアル選定規約
- **MeshStandardMaterial (PBR)**: 金属度（metalness）と粗さ（roughness）による高品質な質感。PCおよびハイエンド向け。
- **MeshLambertMaterial / MeshToonMaterial**: アニメ調・トゥーン調のゲーム、またはモバイル向け軽量レンダリングに最適。
- **InstancedMesh**: 木、岩、コイン、弾幕など、同一形状の大量オブジェクト描画時は必須。ドローコールを1回に集約可能。

---

## 3. ポストプロセス（Post-Processing）
EffectComposer による演出：
- **UnrealBloomPass**: ネオン、魔法エフェクト、爆発の発光感。
- **Vignette / ColorCorrection**: 画面端の減光や映画的なカラーグレーディング。
- **注意点**: スマホブラウザではポストプロセスをオンにするとGPU負荷が跳ね上がるため、設定で「低画質（ポストプロセスOFF）」の切り替えを用意すること。

