# 14
# 6.10
# Создать файл с изображением, в котором присутствуют перепады изображения. С помощью оператора Лапласа обнаружить и выделить эти перепады.
import cv2

img = cv2.imread('../cat.jpg', 0)
laplacian = cv2.Laplacian(img, cv2.CV_64F)
cv2.imshow('Laplacian', laplacian)
cv2.waitKey(0)
