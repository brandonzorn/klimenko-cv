# 3
# 7.3
# Выделить границу методом Канни.
import cv2

img = cv2.imread('../car.webp', 0)
img = cv2.resize(img, None, fx=0.6, fy=0.6, interpolation=cv2.INTER_AREA)
cv2.imshow('Original', img)
edges = cv2.Canny(img, 700, 100, apertureSize=3)
cv2.imshow('xx', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
