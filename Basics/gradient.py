
import cv2 as cv
import numpy as np

image=cv.imread('../Resources/Photos/cats.jpg')
cv.imshow('image',image)

gray=cv.cvtColor(image,cv.COLOR_BGR2GRAY)

#laplacian
lap=cv.Laplacian(gray,cv.CV_64F)
lap=np.uint8(np.absolute(lap))
cv.imshow('laplacian',lap)

#sobel
sobely=cv.Sobel(gray,cv.CV_64F,0,1)
cv.imshow('sobely',sobely)
sobelx=cv.Sobel(gray,cv.CV_64F,1,0)
cv.imshow('sobelx',sobelx)

sobelyx=cv.bitwise_or(sobely,sobelx)
cv.imshow('sobelyx',sobelyx)


cv.waitKey(0)