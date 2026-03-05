import cv2 as cv

from Basics.greyscale import canny
def rescale(image, scale=0.5):
    width = int(image.shape[1] * scale)
    height = int(image.shape[0] * scale)
    dim = (width, height)
    return cv.resize(image, dim, interpolation=cv.INTER_AREA)

image=cv.imread('../Resources/Photos/cestello.jpg')
canny = cv.Canny(image,100,200)
cv.imshow('Canny', rescale(canny, 0.5))


cv.waitKey(0)

cv.destroyAllWindows()