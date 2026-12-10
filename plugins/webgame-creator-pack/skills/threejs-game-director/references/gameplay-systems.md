# Three.js ゲームプレイシステム仕様書

## 1. コアゲームループ
```typescript
class GameLoop {
  private lastTime: number = 0;
  private readonly maxDelta: number = 0.1; // スパイラル防止

  public tick = (time: number) => {
    requestAnimationFrame(this.tick);
    const delta = Math.min((time - this.lastTime) / 1000, this.maxDelta);
    this.lastTime = time;

    // 1. 入力更新
    InputSystem.update();
    // 2. 物理シミュレーション (Cannon-es / Rapier)
    PhysicsWorld.step(1 / 60, delta, 3);
    // 3. エンティティ更新 (移動・AI・アニメーション)
    EntityManager.update(delta);
    // 4. カメラ追従 (Lerp / Slerp)
    CameraController.update(delta);
    // 5. 描画
    renderer.render(scene, camera);
  };
}
```

---

## 2. 操作系 & カメラ制御
- **TPS (三人称視点)**:
  - プレイヤー背後にカメラを配置し、`camera.position.lerp(targetPos, factor)` で滑らかに追従。
  - マウスの左右ドラッグでヨー角回転、上下でピッチ角（上下仰角制限: -30度〜60度）。
- **FPS (一人称視点)**:
  - PointerLockControls によるマウス回転制御。
- **アイソメトリック (見下ろし視点)**:
  - `OrthographicCamera` または固定角度の `PerspectiveCamera` (仰角45度, 回転45度)。

---

## 3. ゲームフィール（Juice）の原則
ゲームプレイの「手応え」「気持ちよさ」を生み出す必須テクニック：
1. **ヒットストップ (Freeze Frame)**:
   - 攻撃が命中した瞬間、`0.05〜0.1秒` ゲームループのデルタ時間を停止させる。
2. **カメラシェイク (Screen Shake)**:
   - 爆発や強攻撃ヒット時に、カメラ位置に減衰するランダムオフセットを加算。
3. **パーティクルフィードバック**:
   - ヒット位置から破片パーティクル（InstancedMesh または Points）を四散させる。

