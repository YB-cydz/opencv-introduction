import cv2
import numpy as np

'''
像素坐标系中,左上角为原点,向右为x轴正方向,向下为y轴正方向
OpenCV中,颜色通道顺序为BGR,而不是RGB
'''

img = cv2.imread('Resource\img2.jpg')#从文件中读取图片
print(f'图片大小: {img.shape}')  # 输出图片的形状

imgResized = cv2.resize(img, (480, 640))  # 修改图片大小,参数:图片,新大小(宽,高)(x,y)
print(f'修改后的图片大小: {imgResized.shape}')  # 输出修改后的

imgCropped = img[0:200, 200:]  # 裁剪图片(y1:y2, x1:x2)
print(f'裁剪后的图片大小: {imgCropped.shape}')  # 输出裁剪后的图片形状

cv2.imshow('output',img)            #展示图片,参数:窗口名,img
cv2.imshow('Resized img', imgResized)  # 展示修改大小后的图片
cv2.imshow('Cropped img', imgCropped)  # 展示裁剪后的图片

cv2.waitKey(0)                      #等待按键按下退出