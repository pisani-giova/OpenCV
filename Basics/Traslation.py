import cv2 as cv
import numpy as np

image=cv.imread('../Resources/Photos/cat.jpg')

cv.imshow('image',image)

#translation

def translate(image,x,y):
    transmat=np.float32([[1,0,x],[0,1,y]]) #è una matrice 2x3 per essere motiplicata alle coordinate dell'immagine
    dimensions=(image.shape[1],image.shape[0])
    return cv.warpAffine(image,transmat,dimensions)

cv.imshow('translate',translate(image,-100,100))
#-x= sinistra e -y= su

cv.waitKey(0)

cv.destroyAllWindows()