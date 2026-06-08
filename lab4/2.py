# 2
# 5.2
# Протестировать функции с адаптивным порогом, задавая последовательно два значения порога, примерно 1/3 и 2/3 от максимума интенсивности. Проанализировать результат пороговой обработки изображения.
import cv2

from matplotlib import pyplot as plt

img = cv2.imread('../cat.jpg', 0)
img = cv2.medianBlur(img, 5)
ret1, th1 = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
th2 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
th3 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
titles = [
    'Original Image',
    'Global Thresholding (v = 127)',
    'Adaptive Mean Thresholding',
    'Adaptive Gaussian Thresholding',
]
images = [img, th1, th2, th3]

for i, img in enumerate(images):
    plt.subplot(2, 3, i + 1), plt.imshow(img)
    plt.title(titles[i])
    plt.xticks([]), plt.yticks([])
plt.show()
