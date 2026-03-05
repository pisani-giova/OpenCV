import cv2 as cv
import numpy as np

image=cv.imread('../Resources/Photos/cats.jpg')
cv.imshow('image',image)

# AverageBlur
average=cv.blur(image,(3,3))
cv.imshow('average',average)

# GaussianBlur
guas=cv.GaussianBlur(image,(3,3),0)
cv.imshow('guas',guas)

# MedianBlur
median=cv.medianBlur(image,3)
cv.imshow('median',median)

# BilaterBlur
bilater=cv.bilateralFilter(image,9,75,75)
cv.imshow('bilater',bilater)






cv.waitKey(0)