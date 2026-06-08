# 8
# 8.5
# Применить операцию цилиндр к изображению, размер ядра равен 40 + №, № – номер по списку группы.
import cv2

img = cv2.imread('../car.webp', cv2.IMREAD_GRAYSCALE)
open = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, (40, 40))
cv2.imshow('open', open)
cv2.waitKey(0)
cv2.destroyAllWindows()
