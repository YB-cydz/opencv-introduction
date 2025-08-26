import cv2
import numpy as np
'''
处理图片的常用方法:
1. 灰度: cvtColor(img, COLOR_BGR2GRAY)
2. 模糊: GaussianBlur(img, (7,7), 0)
3. 边缘检测: Canny(img, 50, 150)
4. 膨胀: dilate(img, kernel, iterations=1)
5. 腐蚀: erode(img, kernel, iterations=1)
'''
kernel = np.ones((5,5), np.uint8)

img = cv2.imread('Resource\img2.jpg')#从文件中读取图片

#灰度,参数:图片,颜色空间转换方式
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 

#模糊,参数:图片,模糊核大小(宽,高)(奇数),标准差
imgBlur = cv2.GaussianBlur(imgGray, (7,7), 0)

#边缘,参数:图片,低阈值,高阈值,低于低阈值的边缘被抑制,高于高阈值的边缘被保留,介于两者之间的边缘被保留或抑制取决于其连接性
imgCanny = cv2.Canny(imgBlur, 50, 150)

#膨胀和腐蚀,用于去除噪声,参数:图片,卷积核,迭代次数,迭代次数越多,越明显
#膨胀会使边缘变粗,腐蚀会使边缘变细
imgDialation = cv2.dilate(imgCanny, kernel=kernel, iterations=1)#膨胀
imgEroded = cv2.erode(imgDialation, kernel=kernel, iterations=1)#腐蚀

cv2.imshow('img',img)
cv2.imshow('Gray img',imgGray)
cv2.imshow('Blur img',imgBlur)
cv2.imshow('Canny img',imgCanny)
cv2.imshow('Dialate img',imgDialation)
cv2.imshow('Eroded img',imgEroded)

cv2.waitKey(0) 