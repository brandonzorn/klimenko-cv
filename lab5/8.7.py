# 10
# 8.7
# Изготовить ядро, его размер выбрать из ряда 33, 35, 53, 55, 57, 37, 73, 75, 57, 77, номер варианта должен быть равен номеру по списку группы. Обработать изображение с помощью выбранного ядра и ядра размером 99. Сравнить результаты обработки изображения этими ядрами.
import cv2
image = cv2.imread('../car.webp', 0)
img = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
close_size = 5
kernel = cv2.getStructuringElement(cv2.MORPH_CROSS, (close_size, close_size))
kernel9 = cv2.getStructuringElement(cv2.MORPH_CROSS, (9, 9))
res = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)
res1 = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel9)
cv2.imshow('image', img)
cv2.imshow('res', res)
cv2.imshow('res1', res1)
cv2.waitKey(0)
cv2.destroyAllWindows()
