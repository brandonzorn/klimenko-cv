# 7
# 8.4
# Трансформировать цветное изображение в полутоновое при его загрузке. Скопировать полутоновое изображение. К первому изображению применить операцию расширения, ко второму эрозию. Затем вычесть из расширенного изображения изображение после эрозии. Результат похож на контур объекта.
import cv2

img = cv2.imread('../car.webp', cv2.IMREAD_GRAYSCALE)
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
open = cv2.morphologyEx(img, cv2.MORPH_GRADIENT, kernel)
cv2.imshow('open', open)
cv2.waitKey(0)
cv2.destroyAllWindows()
