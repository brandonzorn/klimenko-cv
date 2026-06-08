# 5
# 4.5.
# Провести охват изображения в прямоугольник, повернутый так, чтобы площадь этого прямоугольника была минимальной.
import cv2
import numpy as np

img = cv2.imread('../cat.jpg')
if img is None:
    raise RuntimeError('Failed to read image!')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
if len(contours) == 0:
    raise RuntimeError('Контуры не найдены!')
cnt = max(contours, key=cv2.contourArea)
rect = cv2.minAreaRect(cnt)
box = cv2.boxPoints(rect)
box = np.intp(box)
imp = cv2.drawContours(img, [box], 0, (0, 0, 255), 2)
cv2.imshow('xx', imp)
cv2.waitKey(0)
