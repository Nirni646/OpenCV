import cv2 as cv

webcam = cv.VideoCapture(0)

def rescaleFrame(frame, scale = 2):
    width = frame.shape[1]*scale
    height = frame.shape[0]*scale
    dimensions = (width,height)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)

while True:
    isTrue, frame = webcam.read()
    resized_frame = rescaleFrame(frame)
    mirror_frame  =  cv.flip(resized_frame, 1)
    cv.imshow('webcam',mirror_frame)
    if cv.waitKey(20) & 0xff == ord('d'):
        break



webcam.release()
cv.destroyAllWindows