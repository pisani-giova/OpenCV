import cv2
import cv2 as cv
import numpy as np



img=cv.imread('../Resources/Photos/cats.jpg')
blank=np.zeros(img.shape[:3],dtype='uint8')
cv.imshow('blank',blank)

cv.imshow('image',img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)

#blur=cv.GaussianBlur(gray,(5,5),0)

ret,thresh=cv.threshold(gray,125,125,cv.THRESH_BINARY)
cv.imshow('thresh',thresh)

canny=cv.Canny(thresh,125,175)
countour, gerarchie= cv.findContours(canny,cv.RETR_LIST,cv2.CHAIN_APPROX_NONE)

cv.drawContours(blank,countour,-1,(0,0,255),1)
cv.imshow('pisello',blank)

print(f'Number of contours: {len(countour)}')
cv.waitKey(0)