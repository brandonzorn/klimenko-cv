# 6
# 8.3
# Трансформировать цветное изображение в полутоновое при его загрузке, к полутоновому файлу применить операцию открытия.
import cv2

img = cv2.imread('../car.webp', cv2.IMREAD_GRAYSCALE)
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
open = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
close = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)
cv2.imshow('open', open)
cv2.imshow('close', close)
cv2.waitKey(0)
cv2.destroyAllWindows()
