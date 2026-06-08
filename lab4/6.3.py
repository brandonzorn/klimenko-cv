# 7
# 6.3
# Провести усреднение изображения с помощью функции cv2.blur(), используя ядро 5×5.
import cv2
from matplotlib import pyplot as plt

img = cv2.imread('../cat.jpg', cv2.IMREAD_GRAYSCALE)
blur = cv2.blur(img, (5, 5))
plt.subplot(121), plt.imshow(img, cmap='gray'), plt.title('Original')
plt.xticks([]), plt.yticks([])
plt.subplot(122), plt.imshow(blur, cmap='gray'), plt.title('blurred')
plt.xticks([]), plt.yticks([])
plt.show()
