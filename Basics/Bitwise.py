
import cv2 as cv
import numpy as np

blank=np.zeros((400,400),dtype=np.uint8)
rectangle=cv.rectangle(blank.copy(),(30,30),(370,370),255,-1)
circle=cv.circle(blank.copy(),(200,200),200,200,-1)
cv.imshow('rectangle',rectangle)
cv.imshow('circle',circle)

#bitwise AND
b_and=cv.bitwise_and(rectangle,circle)
cv.imshow('and',b_and)

#bitwise OR
b_or=cv.bitwise_or(rectangle,circle)
cv.imshow('or',b_or)

#bitwise XOR
b_xor=cv.bitwise_xor(rectangle,circle)
cv.imshow('xor',b_xor)

#bitwise NOT
b_not=cv.bitwise_not(rectangle)
cv.imshow('not',b_not)

#image=cv.imread('../Resources/Photos/cats.jpg')
#cv.imshow('image',image)
cv.waitKey(0)

