# 3
# 5.3
# Загрузить модули cv2, random, PIL. Создать зашумленное изображение.
import random

from PIL import Image, ImageDraw

image = Image.open('../cat.jpg')
draw = ImageDraw.Draw(image)
width, height = image.size
pix = image.load()
for i in range(width):
    for j in range(height):
        rand = random.randint(0, 200)
        a = pix[i, j][0] + rand
        b = pix[i, j][1] + rand
        c = pix[i, j][2] + rand
        if a > 255:
            a = 255
        if b > 255:
            b = 255
        if c > 255:
            C = 255
        draw.point((i, j), (a, b, c))
image.show()
