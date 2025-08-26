import cv2
import numpy as np

'''
检测形状,主要步骤:
1. 读取图片
2. 转换为灰度图像
3. 高斯模糊
4. 边缘检测
5. 查找轮廓
6. 多边形逼近获取顶点数
7. 根据轮廓的顶点数判断形状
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

def Get_contours(img):
    contours, hierarchy = cv2.findContours(img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)  # 查找轮廓,参数:图片,轮廓检索模式,轮廓近似方法
    for cnt in contours:
        area = cv2.contourArea(cnt)  # 计算轮廓面积
        print(area)
        if area > 500:  # 过滤掉小面积的轮廓
            cv2.drawContours(imgContour, cnt, -1, (255, 0, 0), 3)  # 绘制轮廓,参数:图片,轮廓,-1表示绘制所有轮廓,(B,G,R),厚度
            peri = cv2.arcLength(cnt, True)  # 计算轮廓周长,参数:轮廓,是否闭合
            print(peri)
            approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)  # 多边形逼近,参数:轮廓,精度(越小越精确),是否闭合
            print(len(approx))
            objCor = len(approx)  # 获取多边形的顶点数
            x, y, w, h = cv2.boundingRect(approx)  # 获取边界框,参数:多边形
            if objCor == 3:
                objectType = "Tri"
            elif objCor == 4:
                aspRatio = w / float(h)  # 计算宽高比
                if aspRatio > 0.95 and aspRatio < 1.05:
                    objectType = "Square"
                else:
                    objectType = "Rect"
            elif objCor > 4:
                objectType = "Circle"
            else:
                objectType = "None"

            cv2.rectangle(imgContour, (x, y), (x + w, y + h), (0, 255, 0), 2)  # 绘制边界框

            cv2.putText(imgContour, objectType,
                        (x + (w // 2) - 5, y + (h // 2) - 5), cv2.FONT_HERSHEY_COMPLEX, 0.7,
                        (0, 0, 0), 2)

img = cv2.imread('Resource\shape.jpg')#从文件中读取图片
imgContour = img.copy()  # 复制图片用于绘制轮廓

imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # 转换为灰度图像
imgBlur = cv2.GaussianBlur(imgGray, (7, 7), 1)  # 高斯模糊,参数:图片,卷积核(奇数,奇数),标准差
imgCanny = cv2.Canny(imgBlur, 50, 50)  # 边缘检测,参数:图片,阈值1,阈值2

Get_contours(imgCanny)

imgStack = stackImages(1.2, ([img, imgBlur],
                             [imgCanny, imgContour]))  # 堆叠图片

cv2.imshow('output',imgStack)            #展示图片,参数:窗口名,img
cv2.waitKey(0)                      #等待按键按下退出