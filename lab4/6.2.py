# 6
# 6.2
# Провести сглаживание изображения с помощью функции cv2.filter2D(), используя ядро 5×5.
import cv2
import numpy as np
from matplotlib import pyplot as plt

img = cv2.imread('../cat.jpg')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
kernel_size = 5
kernel = np.ones((kernel_size, kernel_size), np.float32) / 25
dst = cv2.filter2D(img_gray, -1, kernel)
plt.subplot(131), plt.imshow(img_rgb), plt.title('Original')
plt.xticks([]), plt.yticks([])
plt.subplot(132), plt.imshow(img_gray, cmap='gray'), plt.title('Original gray')
plt.xticks([]), plt.yticks([])
plt.subplot(133), plt.imshow(dst, cmap='gray'), plt.title('Averaging')
plt.xticks([]), plt.yticks([])
plt.show()
