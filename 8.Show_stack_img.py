import cv2
import numpy as np

'''
堆叠的本质是矩阵的拼接,因此堆叠的图片必须具有相同的高度或宽度
或者说读取到的img本身就是矩阵
'''

def stackImages(scale, imgArray):

    row = len(imgArray)# 获取行数
    col = len(imgArray[0])# 获取列数

    x_offset_scale = int(imgArray[0][0].shape[1] * scale)  # 每张图片的宽度乘以缩放比例
    y_offset_scale = int(imgArray[0][0].shape[0] * scale)  # 每张图片的高度乘以缩放比例


    # 计算堆叠后的图片的高度和宽度
    width = col * x_offset_scale
    height = row * y_offset_scale

    # 创建一个空白图像用于堆叠
    stackedImage = np.zeros((height, width, 3), dtype=np.uint8)

    y_offset = 0
    for x in range(row):
        x_offset = 0
        for y in range(col):
            img = imgArray[x][y]
            if img is None:
                continue
            # 调整图片大小
            img = cv2.resize(img, (x_offset_scale, y_offset_scale))
            if len(img.shape) == 2:  # 如果是灰度图像
                img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

            # 将图片放入堆叠图像中
            stackedImage[y_offset:y_offset + y_offset_scale, x_offset:x_offset + x_offset_scale] = img
            x_offset += x_offset_scale
        y_offset += y_offset_scale

    return stackedImage

img = cv2.imread('Resource\card.jpg')#从文件中读取图片

black = np.zeros((img.shape[0], img.shape[1]), np.uint8)  # 创建一个黑色图像


#横向堆叠
imgHor = np.hstack((img, img))  # 水平堆叠两张图片
#纵向堆叠
imgVer = np.vstack((img, img))  # 垂直堆叠两张图片

imgStack = stackImages(0.8, ([img, black], [img, img]))

cv2.imshow('Stacked Image', imgStack)  # 展示堆叠后的图片
cv2.imshow('Horizontal Stack', imgHor)  # 展示横向堆叠的图片
cv2.imshow('Vertical Stack', imgVer)  # 展示纵向堆叠的图片

cv2.waitKey(0)  # 等待按键按下