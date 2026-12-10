# Three.js 10大フレームドロップパターンと修復ガイド
Based on gykim80/andrew_game_perf

AIが生成したThree.jsコードで頻出する、パフォーマンス低下・クラッシュの典型原因と解決パターンです。

---

## パターン 1: ループ内での `new THREE.Vector3()` 生成 (GC圧迫)
- **問題**: `tick()` や `update()` の中で毎フレーム `new THREE.Vector3()` や `new THREE.Color()` を生成すると、ガベージコレクション（GC）が頻発して定期的なカクつき（Stuttering）が発生する。
- **解決**: クラスメンバやモジュールスコープに再利用用のダミー変数を1つ保持する。
  ```typescript
  // 悪い例: 毎フレーム生成
  mesh.position.add(new THREE.Vector3(0, 1, 0).multiplyScalar(delta));

  // 良い例: 一時変数の再利用
  const _tempVec = new THREE.Vector3();
  _tempVec.set(0, 1, 0).multiplyScalar(delta);
  mesh.position.add(_tempVec);
  ```

---

## パターン 2: ドローコールの爆発 (大量の個別 Mesh 生成)
- **問題**: 100本の木や500個の弾をすべて個別の `new THREE.Mesh()` で作成すると、ドローコールが数百回に達しFPSが激減する。
- **解決**: `THREE.InstancedMesh` を使用し、1つのドローコールで数千個を描画する。

---

## パターン 3: リソース破棄漏れによるメモリリーク (Dispose Leak)
- **問題**: 敵や弾が消滅した際、`scene.remove(mesh)` だけを行うと、GPU上のジオメトリ・テクスチャ・マテリアルが解放されずメモリが蓄積してブラウザがクラッシュする。
- **解決**: 必ず明示的に `dispose()` を呼ぶ。
  ```typescript
  mesh.geometry.dispose();
  if (Array.isArray(mesh.material)) {
    mesh.material.forEach(m => m.dispose());
  } else {
    mesh.material.dispose();
  }
  scene.remove(mesh);
  ```

---

## パターン 4: シャドウマップ解像度過大・更新頻度高すぎ
- **問題**: シャドウマップを全ライトで4096pxにする、または静的な影を毎フレーム再計算する。
- **解決**: 影はメインの DirectionalLight 1灯に絞り、解像度は 1024〜2048px に留める。静的な建物のみの影なら `renderer.shadowMap.autoUpdate = false` を活用。

---

## パターン 5: Raycasterの過剰実行
- **問題**: 毎フレーム `raycaster.intersectObjects(scene.children, true)` を呼び、全オブジェクトと総当たり判定を行う。
- **解決**: 判定対象のレイヤーを設定するか、インタラクティブ対象のみを配列 `targetObjects` に登録して絞り込む。

---

## パターン 6: リサイズ時の pixelRatio 未クランプ
- **問題**: `renderer.setPixelRatio(window.devicePixelRatio)` をそのまま指定すると、4KスマホやRetinaディスプレイで 3x（3840x2160超）描画になり、極度のGPU負荷となる。
- **解決**: `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))` で最大2倍に制限する。

