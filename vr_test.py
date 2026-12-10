import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# 表示したい全体の解像度（モニターやウィンドウのサイズに合わせる）
CANVAS_W, CANVAS_H = 1920, 1080

window_name = "Black Margin View"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, CANVAS_W, CANVAS_H)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 1枚あたりの映像サイズを指定（例: 横640 x 縦480）
    img = cv2.resize(frame, (640, 480))
    # 2枚横に連結（全体の映像サイズは 1280 x 480 になる）
    combined = cv2.hconcat([img, img.copy()])
    h, w, _ = combined.shape

    # 1. 全体が真っ黒（画素値がすべて0）の背景画像を作成
    canvas = np.zeros((CANVAS_H, CANVAS_W, 3), dtype=np.uint8)

    # 2. 中央に配置するための左上の座標を計算
    x_offset = (CANVAS_W - w) // 2
    y_offset = (CANVAS_H - h) // 2

    # 3. 黒い背景の中央に映像を貼り付け
    canvas[y_offset : y_offset + h, x_offset : x_offset + w] = combined

    cv2.imshow(window_name, canvas)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
