# 7
# 4.7.
# Провести охват изображения в эллипс, повернутый так, чтобы площадь этого эллипса была минимальной.
import cv2

img = cv2.imread('../cat.jpg')
if img is None:
    raise RuntimeError('Failed to read image!')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
if len(contours) == 0:
    raise RuntimeError('Контуры не найдены!')
cnt = max(contours, key=cv2.contourArea)

ellipse = cv2.fitEllipse(cnt)
imag = cv2.ellipse(img, ellipse, (0, 255, 0), 2)
cv2.imshow('xx', imag)
cv2.waitKey(0)
