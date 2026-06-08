# 2
# 7.2
# Протестировать функцию поиска контура cv2.findContours с аргументом cv2.CHAIN_APPROX_SIMPLE, который экономит память.
import cv2

img = cv2.imread('../car.webp', 0)
img1 = cv2.imread('../car.webp', 1)
cv2.imshow('Original', img)
image = cv2.medianBlur(img, 5)
thresh = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 3, 10)
cv2.imshow('Thresh', thresh)
contours, hierarchy = cv2.findContours(
    thresh.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE
)
cv2.imshow('Contours', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
