# 10
# 4.10.
# Выполнить аппроксимацию контура, полагая epsilon =1%, epsilon=5% и epsilon=10%.
import cv2
import numpy as np
from matplotlib import pyplot as plt

img = cv2.imread('../cat.jpg', cv2.IMREAD_GRAYSCALE)
ret, thresh = cv2.threshold(img, 0, 255, 0)
contours, hierarchy = cv2.findContours(thresh, 2, 3)
imag = cv2.imread('../cat.jpg')
plt.subplot(1, 3, 1)
plt.title('Original')
plt.imshow(img, 'gray')
plt.subplot(1, 3, 2)
plt.title('Epsilon = 10%')
for i in range(len(contours)):
    cnt = contours[i]
    epsilon = 0.01 * cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, epsilon, True)
    cv2.drawContours(imag, [approx], -1, (255, 255, 255), 2)
plt.imshow(imag)
plt.subplot(1, 3, 3)
plt.title('Epsilon = 1%')
imAg = cv2.imread('../cat.jpg')
for i in range(len(contours)):
    cnt = contours[i]
    epsilon = 0.1 * cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, epsilon, True)
    cv2.drawContours(imAg, [approx], -1, (255, 255, 255), 2)
plt.imshow(imAg)
plt.show()
