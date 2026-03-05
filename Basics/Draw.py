import cv2 as cv
import numpy as np
#crea letteralmente una matrice di zeri 500x700 e oggi elemento della matrice è di tipo dtype
blank=np.zeros((500,500,3),dtype='uint8')
cv.imshow('Blank', blank)
#paint

#verde
blank[100:200]=0,255,0

blank[200:300]=200,200,255


#grigio
#blank[:]=100,100,100



#rectagle
#                   origine  posizione  colore  thickness
cv.rectangle(blank,(0,0),(200,200),(255,0,0),10)

#circle

cv.circle(blank,(200,200),100,(100,100,100),3)

#line

cv.line(blank,(400,200),(200,200),(0,100,100),3)

#scrivere

cv.putText(blank , 'accipicchia!', (250,250),cv.FONT_HERSHEY_PLAIN,5,(255,255,255),5)

cv.imshow('blank_painted', blank)

cv.waitKey(0)