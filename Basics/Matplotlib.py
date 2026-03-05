import cv2 as cv
import matplotlib.pyplot as plt

image=cv.imread('../Resources/Photos/cats.jpg')
rgb=cv.cvtColor(image,cv.COLOR_BGR2RGB)
plt.imshow(image)

plt.show()