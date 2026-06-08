# 11
# 4.11.
# Нарисовать прямоугольник в месте, где нужно вырезать фрагмент (см. рис. 3), вывести на экран фрагмент, ограниченный прямоугольником, увеличив этот фрагмент. Определить размер изображения, его центр и повернуть его на 90 градусов.
import cv2

img = cv2.imread('../car.webp', 0)
if img is None:
    raise RuntimeError('Could not open image')
image = cv2.rectangle(img, (370, 210), (750, 300), (0, 0, 255), 2)
cv2.imshow("Image", image)
crop = img[210:300, 370:750]
piece = cv2.resize(crop, (200, 100), interpolation=cv2.INTER_LINEAR)
cv2.imshow("Area", piece)
(h, w) = piece.shape[:2]
print(w, h)
center = (w / 2, h / 2)
M = cv2.getRotationMatrix2D(center, 90, 1.0)
rotated = cv2.warpAffine(piece, M, (200, 370))
cv2.imshow("Rotated", rotated)
cv2.waitKey()
