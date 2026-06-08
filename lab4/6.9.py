# 13
# 6.9
# Используя оператор Робертса, выделить линии на изображении.
import cv2
import numpy as np

img = cv2.imread('../car.webp', 0)
img = cv2.resize(img, (900, 600))
kernel1 = np.array([[1, 0], [0, 1]])
kernel2 = np.array([[0, 1], [0, 1]])
img_robx = cv2.filter2D(img, -1, kernel1)
img_roby = cv2.filter2D(img, -1, kernel2)
output_image = img_robx + img_roby
cv2.imshow('output_image', output_image)
cv2.waitKey(0)
