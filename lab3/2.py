# 2
# 4.2.
# Определить размер изображения и сдвинуть изображение на 100 столбцов и 50 строк.
import numpy as np
import cv2

img = cv2.imread('../cat.jpg', 0)
if img is None:
    raise RuntimeError("Could not read image from file")
rows, cols = img.shape
M = np.float32([[1, 0, 100], [0, 1, 50]])
dst = cv2.warpAffine(img, M, (cols, rows))
cv2.imshow('img', dst)
cv2.waitKey(0)
