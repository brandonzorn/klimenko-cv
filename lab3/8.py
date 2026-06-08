# 8
# 4.8.
# Провести прямую линию вдоль оси симметрии изображения.
import cv2

img = cv2.imread('../cat.jpg', cv2.IMREAD_GRAYSCALE)
if img is None:
    raise RuntimeError('Failed to read image!')
ret, thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
inv = cv2.bitwise_not(thresh)
contours, hierarchy = cv2.findContours(inv, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
if len(contours) == 0:
    raise RuntimeError('Контуры не найдены!')
cnt = max(contours, key=cv2.contourArea)
rows, cols = inv.shape[:2]
[vx, vy, x, y] = cv2.fitLine(cnt, cv2.DIST_L2, 0, 0.01, 0.01)
vx = vx.item()
vy = vy.item()
x = x.item()
y = y.item()
lefty = int((-x * vy / vx) + y)
righty = int(((cols - x) * vy / vx) + y)
img = cv2.line(img, (cols - 1, righty), (0, lefty), (0, 255, 0), 2)
cv2.imshow('xx', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
