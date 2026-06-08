# 5
# 8.2
# Для демонстрации удаления шума создать зашумленный файл, затем к зашумленному файлу применить операцию открытия.
import cv2
import random

import numpy as np
from PIL import Image, ImageDraw

image = Image.open('../cat.jpg')
draw = ImageDraw.Draw(image)
width, height = image.size
pixels = image.load()
for i in range(width):
    for j in range(height):
        rand = random.randint(0, 200)
        a = pixels[i, j][0] + rand
        b = pixels[i, j][1] + rand
        c = pixels[i, j][2] + rand
        if a > 255:
            a = 255
        if b > 255:
            b = 255
        if c > 255:
            c = 255
        draw.point((i, j), (a, b, c))

image.save('../cat1.jpg')
img_cv = cv2.imread('../cat1.jpg')
gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
opening = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel)
cv2.imshow('opening', opening)
cv2.waitKey(0)
cv2.destroyAllWindows()
