
import cv2 as cv
import numpy as np

image=cv.imread('../Resources/Photos/cats.jpg')
cv.imshow('image',image)

gray=cv.cvtColor(image,cv.COLOR_BGR2GRAY)

#simple thresh
treshold,thresh=cv.threshold(gray,150,255,cv.THRESH_BINARY)
cv.imshow('thresh',thresh)

#inverse
treshold_inv,thresh_inv=cv.threshold(gray,150,255,cv.THRESH_BINARY_INV)
cv.imshow('thresh_inv',thresh_inv)

#adaptive thresh
thresh_ad = cv.adaptiveThreshold(gray,255,cv.ADAPTIVE_THRESH_MEAN_C,cv.THRESH_BINARY,11,3)
cv.imshow('thresh_ad',thresh_ad)


cv.waitKey(0)
