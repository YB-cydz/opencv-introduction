import cv2
import numpy as np
'''
透视变换的一般方法:
1. 读取图片
2. 定义两个点集(原始点集和目标点集,要求点的顺序一致)
3. 获取透视变换矩阵
4. 应用透视变换
'''
img = cv2.imread('Resource\card.jpg')#从文件中读取图片

#实时输出鼠标位置
def mousePoints(event, x, y, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN:  # 鼠标左键按下事件
        print(f'鼠标位置: ({x}, {y})')  # 输出鼠标位置

w, h = 250, 350  # 目标图像的宽度和高度

#定义四个点,参数:图片,点的坐标(x,y)
points1 = np.float32([[223,43], [304,130], [90,160], [172,253]])
points2 = np.float32([[0,0], [w,0], [0,h], [w,h]])

# 获取透视变换矩阵，参数:原始点,目标点
transform_matrix = cv2.getPerspectiveTransform(points1, points2)  

# 应用透视变换，参数:图片,变换矩阵,输出大小(宽,高)(x,y)
img_output = cv2.warpPerspective(img, transform_matrix, (w, h)) 

cv2.imshow('Image', img)  # 展示原始图片
cv2.imshow('Warped Image', img_output)  # 展示透视变换后的图片

cv2.setMouseCallback('Image', mousePoints)  # 设置鼠标回调函数

cv2.waitKey(0)  # 等待按键按下