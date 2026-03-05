import cv2 as cv

Video = cv.VideoCapture('../Resources/Videos/kitten.mp4')

while(True):
    istrue, frame = Video.read()

    cv.imshow('video', frame)
    if cv.waitKey(20) & 0xFF == ord('d'):
        break
Video.release()
cv.destroyAllWindows()