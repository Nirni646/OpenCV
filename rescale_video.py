import cv2 as cv

capture = cv.VideoCapture('Videos/dog.mp4')

def rescaleFrame(frame,scale=0.5):
    width = int(frame.shape[1]*scale)
    height = int(frame.shape[0]*scale)
    dimensions = (width,height)

    return cv.resize(frame,dimensions,interpolation = cv.INTER_AREA)

while True:
    isTrue, frame = capture.read()
    resized_frame = rescaleFrame(frame)
    cv.imshow('Videos',resized_frame)

    if cv.waitKey(20) & 0xff == ord('d'):
        break

capture.release()
cv.destroyAllWindows()

