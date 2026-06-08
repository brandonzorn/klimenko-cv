# 3
# 4.3.
# Определить размер изображения, его центр и повернуть его на 90 градусов.
import cv2

img = cv2.imread('../cat.jpg', cv2.IMREAD_GRAYSCALE)
if img is None:
    raise RuntimeError("Could not read image")
rows, cols = img.shape
M = cv2.getRotationMatrix2D((cols / 2, rows / 2), 90, 1)
dst = cv2.warpAffine(img, M, (cols, rows))
cv2.imshow('img', dst)
cv2.waitKey(0)
