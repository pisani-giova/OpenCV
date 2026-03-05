
import cv2 as cv
import numpy as np


image=cv.imread('../Resources/Photos/cats.jpg')
cv.imshow('image',image)

blank=np.zeros(image.shape[:2],dtype=np.uint8)
cv.imshow('blank',blank)

mask=cv.rectangle(blank,(image.shape[1]//2,image.shape[0]//2),(image.shape[1]//2+100,image.shape[0]//2+100),255,-1)
cv.imshow('mask',mask)

masked=cv.bitwise_and(image,image,mask=mask)
cv.imshow('masked',masked)

cv.waitKey(0)

