import cv2

img = cv2.imread('Resource\img2.jpg')#从文件中读取图片
cv2.imshow('output',img)            #展示图片,参数:窗口名,img
cv2.waitKey(0)                      #等待按键按下退出