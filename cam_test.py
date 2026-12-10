import cv2

# ウェブカメラのキャプチャを開始
cap = cv2.VideoCapture(0)

# サイズ変更
window_name = "Webcam Live"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

# キャプチャがオープンしている間続ける
while(cap.isOpened()):
    # フレームを読み込む
    ret, frame = cap.read()
    if ret == True:

        # 必要に応じて1枚あたりのサイズや比率を先に調整（例: 横640 x 縦480）
        frame_resized = cv2.resize(frame, (640, 480))
        # 同じ映像を2枚コピーして横に連結（cv2.hconcat を使用）
        # ※加工を分ける場合は frame_resized.copy() を使うと安全です
        combined_frame = cv2.hconcat([frame_resized, frame_resized.copy()])

        # フレームを表示
        cv2.imshow(window_name, combined_frame)

        # 'q'キーが押されたらループから抜ける
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break

# キャプチャをリリースし、ウィンドウを閉じる
cap.release()
cv2.destroyAllWindows()

