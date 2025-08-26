import cv2
import numpy as np
'''
检测颜色,同时创建滑块方便调整参数
关键点在于inRange函数和bitwise_and函数
主要步骤:
1. 读取图片
2. 转换为HSV颜色空间
3. 修改HSV的上下限
4. 使用inRange函数创建蒙版
5. 使用bitwise_and函数将蒙版应用于原始图片
6. 显示结果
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

def empty(a):
    pass

cv2.namedWindow('Trackbars')  # 创建一个窗口用于滑块
cv2.resizeWindow('Trackbars', 640, 240)  # 调整窗口
cv2.createTrackbar('Hue Min', 'Trackbars', 0, 179, empty)  # 创建滑块:色调最小值,参数:滑块名,窗口名,最小值,最大值,回调函数
cv2.createTrackbar('Hue Max', 'Trackbars', 179, 179,empty)  # 创建滑块:色调最大值
cv2.createTrackbar('Sat Min', 'Trackbars', 0, 255, empty)  # 创建滑块:饱和度最小值
cv2.createTrackbar('Sat Max', 'Trackbars', 255, 255, empty)  # 创建滑块:饱和度最大值
cv2.createTrackbar('Val Min', 'Trackbars', 0, 255, empty)  # 创建滑块:亮度最小值
cv2.createTrackbar('Val Max', 'Trackbars', 255, 255, empty)  # 创建滑块:亮度最大值

img = cv2.imread('Resource/apple.jpg')  # 从文件中读取图片
imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 将图片从BGR转换为HSV颜色空间

while True:
    h_min = cv2.getTrackbarPos('Hue Min', 'Trackbars')  # 获取滑块:色调最小值,参数:滑块名,窗口名
    h_max = cv2.getTrackbarPos('Hue Max', 'Trackbars')  # 获取滑块:色调最大值
    s_min = cv2.getTrackbarPos('Sat Min', 'Trackbars')  # 获取滑块:饱和度最小值
    s_max = cv2.getTrackbarPos('Val Min', 'Trackbars')  # 获取滑块:亮度最小值
    v_max = cv2.getTrackbarPos('Sat Max', 'Trackbars')  # 获取滑块:饱和度最大值
    v_min = cv2.getTrackbarPos('Val Max', 'Trackbars')  # 获取滑块:亮度最大值
    print(h_min, h_max, s_min, s_max, v_min, v_max)  # 打印滑块值

    lower = np.array([h_min, s_min, v_min])  # 下限,参数:色调,饱和度,亮度
    upper = np.array([h_max, s_max, v_max])  # 上限,参数:色调,饱和度,亮度

    # 创建掩码,参数:图片,下限,上限
    # inRange函数会将图片中在下限和上限之间的像素设置为255,其他像素设置为0
    # 这样可以提取出指定颜色范围内的像素
    mask = cv2.inRange(imgHSV, lower, upper) 

    # 应用掩码,参数:图片(原始输入图像),图片(与第一个相同，因为我们只需要保留原始图像的像素值),掩码
    # bitwise_and函数会将图片中掩码为255的像素与图片进行按位与操作
    # 这样可以提取出指定颜色范围内的像素
    imgResult = cv2.bitwise_and(img, img, mask=mask)

    imgStack = stackImages(1.2, ([img, imgHSV], [mask, imgResult]))  # 堆叠图片

    cv2.imshow('Stacked Image', imgStack)  # 展示堆叠后的图片  

    # cv2.imshow('img', img)  # 展示图片
    # cv2.imshow('imgHSV', imgHSV)  # 展示图片
    # cv2.imshow('mask', mask)  # 展示图片
    # cv2.imshow('imgResult', imgResult)  # 展示图片
    
    if cv2.waitKey(1) & 0xFF == ord('q'):  # 按'q'退出
        break