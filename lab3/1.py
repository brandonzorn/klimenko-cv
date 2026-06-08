# 1
# 4.1.
# Изменить размер изображения.
import cv2

img = cv2.imread('../cat.jpg', 0)
if img is None:
    raise RuntimeError('Could not read image.')

# Первый способ изменения размера задается в процентах
scale_percent = 50
width = int(img.shape[1] * scale_percent / 100)
height = int(img.shape[0] * scale_percent / 100)
dim = (width, height)
resized = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)
print('Resized Dimensions : ', resized.shape)
cv2.imshow("Resized image", resized)
cv2.waitKey(0)

# Второй способ изменения размера задается вручную
print('Original Dimensions : ', img.shape)
width = 58
height = 71
dim1 = (width, height)
resized1 = cv2.resize(img, dim1, interpolation=cv2.INTER_AREA)
print('Resized Dimensions : ', resized1.shape)
cv2.imshow("Resized image", resized1)
cv2.waitKey(0)

res = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
height, width = img.shape[:2]
res = cv2.resize(img, (2 * width, 2 * height), interpolation=cv2.INTER_CUBIC)
cv2.imshow('img', img)
cv2.imshow('res', res)
cv2.waitKey(0)
