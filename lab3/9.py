# 9
# 4.9.
# Нарисовать контур, охватывающий изображение, толщиной 2, вывести полученное изображение на экран.
import cv2

image = cv2.imread('../cat.jpg')
if image is None:
    raise RuntimeError('Could not open image')
original_image = image
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 50, 200)
contours, hierarchy = cv2.findContours(edges.copy(),
                                       cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
for cnt in contours:
    hull = cv2.convexHull(cnt)
    cv2.drawContours(image, [hull], 0, (0, 255, 0), 2)
cv2.imshow('xx', image)
cv2.waitKey(0)
