import cv2 as cv
import numpy as np

def rotate(image,angle,rotationpoint=None):
    (height, width) = image.shape[:2]
    dim=(width,height)
    if rotationpoint is None:
        rotationpoint=(width//2,height//2)

    rotmap=cv.getRotationMatrix2D(rotationpoint,angle,1.0)
    return cv.warpAffine(image,rotmap,dim)


image = cv.imread('../Resources/Photos/cat.jpg')
cv.imshow('Cat image',image)
cv.imshow( 'Cat rotated',rotate(image,180,(300,300)))
cv.waitKey(0)
cv.waitKey(0)

