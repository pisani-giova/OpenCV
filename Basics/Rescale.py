import cv2 as cv
#praticamente modifichi l'immagine o frame prima con questa funzione è puoi continui come al solito
def rescale(image, scale=0.5):
    width = int(image.shape[1] * scale)
    height = int(image.shape[0] * scale)
    dim = (width, height)
    return cv.resize(image, dim, interpolation=cv.INTER_AREATER)

#rescale imagine
image= cv.imread('../Resources/Photos/cat_large.jpg')
cv.imshow('Cat', image)

image_resc= rescale(image)
cv.imshow('Cat_rescale', image_resc)

cv.waitKey(0)

#rescale video

Video = cv.VideoCapture('../Resources/Videos/kitten.mp4')

while(True):
    istrue, frame = Video.read()
    cv.imshow('video_rescale', rescale(frame))
    cv.imshow('video', frame)
    if cv.waitKey(20) & 0xFF == ord('d'):
        break
Video.release()
cv.destroyAllWindows()

