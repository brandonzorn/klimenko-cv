# 5
# 6.1
# Создать файл с зашумлением изображения шумом типа соль-перец.
import cv2
import numpy as np
import random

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


image = cv2.imread('../cat.jpg')
if image is None:
    raise RuntimeError('Could not read image!')
noise_img = sp_noise(image, 0.3)
cv2.imshow("Img", noise_img)
cv2.waitKey(0)
