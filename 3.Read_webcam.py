import cv2
import time

'''
打开摄象头一般需要花大约10s
'''
cap = cv2.VideoCapture(0)#从摄像头获取视频,0表示默认摄像头,参数为摄像头编号

# 修改摄像头参数,例如分辨率和帧率
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # 设置宽度
cap.set(cv2.CAP_PROP_FPS, 60)#修改参数,参数列表:要修改的参数,值
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)  # 设置高度

print("摄像头已打开,按q退出窗口")

while True:
    success, img = cap.read()#从cap中读取帧,success:bool 表示是否读取到帧,img为读取到的帧
    if not success:
        print("无法读取帧")
        break
    cv2.imshow('video', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):#按q退出窗口
        break