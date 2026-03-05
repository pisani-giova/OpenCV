import cv2 as cv
import numpy as np



image=cv.imread('../Resources/Photos/cats.jpg')
cv.imshow('cats',image)

blank=np.zeros(image.shape[:2],dtype='uint8')

b,g,r=cv.split(image)
cv.imshow('r',r)
cv.imshow('g',g)
cv.imshow('b',b)

print(image.shape)
print(b.shape)
print(g.shape)
print(r.shape)

merged=cv.merge([b,g,r])
blue=cv.merge([b,blank,blank])
green=cv.merge([blank,g,blank])
red=cv.merge([blank ,blank,r])
cv.imshow('blue',blue)
cv.imshow('green',green)
cv.imshow('red',red)

cv.imshow('merged',merged)


cv.waitKey(0)