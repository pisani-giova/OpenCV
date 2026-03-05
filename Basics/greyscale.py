import cv2 as cv

image= cv.imread('../Resources/Photos/park.jpg')

cv.imshow('Boston', image)

#convert to grayscale
gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

cv.imshow('Cat grigio', gray)

#blur

blur=cv.GaussianBlur(image,(1,5),cv.BORDER_DEFAULT)
cv.imshow('Blur', blur)

#bordi
canny = cv.Canny(image,100,200)
cv.imshow('Canny', canny)

#dilatato
dilatato = cv.dilate(canny,(3,3),iterations=5)
cv.imshow('dilatato', dilatato)

#eroding
erod = cv.erode(dilatato,(3,3),iterations=5)
cv.imshow('eroded', erod)

cv.waitKey(0)
cv.destroyAllWindows()