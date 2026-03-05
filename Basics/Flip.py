import cv2 as cv
import numpy as np
img=cv.imread('../Resources/Photos/cat.jpg')
cv.imshow('image',img)

#flip
flip=cv.flip(img,-1)
cv.imshow('flip',flip)
cv.waitKey(0)