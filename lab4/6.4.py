# 8
# 6.4
# Добавить к исходному изображению 20−30% шума с помощью ранее разработанного скрипта. Провести фильтрацию изображения по Гауссу, используя ядро 5×5.
import random

import cv2
import numpy as np
from matplotlib import pyplot as plt

red, green, blue = (255, 0, 0), (0, 255, 0), (0, 0, 255)
rgb = [red, green, blue]


def sp_noise(image, prob):
    output = np.zeros(image.shape, np.uint8)
    thresh = 1 - prob
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            rdn = random.random()
            if rdn > thresh:
                output[i][j] = random.choice(rgb)
            else:
                output[i][j] = image[i][j]
    return output


img = cv2.imread('../cat.jpg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
noised = sp_noise(img, 0.3)
blur = cv2.GaussianBlur(noised, (5, 5), 0)
plt.subplot(121), plt.imshow(img, cmap='gray'), plt.title('Original')
plt.xticks([]), plt.yticks([])
plt.subplot(122), plt.imshow(blur, cmap='gray'), plt.title('blurred')
plt.xticks([]), plt.yticks([])
plt.show()
