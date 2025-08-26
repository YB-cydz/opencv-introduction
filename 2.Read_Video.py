import cv2

cap = cv2.VideoCapture('Resource/fix_panner.py - Visual Studio Code 2025-08-01 18-21-18.mp4')#从文件中获取视频

while True:
    success, img = cap.read()#从cap中读取帧,success:bool 表示是否读取到帧,img为读取到的帧
    if not success:   # 视频读到最后一帧 或 打不开
        print("⚠️ 无法读取帧（可能是视频结束或路径错误）")
        break
    cv2.imshow('video', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):#按q退出窗口
        break