# 12
# 6.8
# Создать файл с изображением, который обязательно содержит вертикальные и горизонтальные линии. С помощью оператора Превитта обнаружить и выделить эти линии.
import cv2
import numpy as np

img = cv2.imread('../cat.jpg', 0)
img = cv2.resize(img, (900, 600))
kernel_x = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]])
kernel_y = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
img_prewittx = cv2.filter2D(img, -1, kernel_x)
img_prewitty = cv2.filter2D(img, -1, kernel_y)
cv2.imshow('Img on X', img_prewittx)
cv2.waitKey(0)
