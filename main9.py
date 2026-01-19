import cv2
import numpy as np

def click_event_practice(event, w, h, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print('left button: down')
        print((w, h))
    elif event == cv2.EVENT_LBUTTONUP:
        print('left button: up')
    elif event == cv2.EVENT_RBUTTONDOWN:
        print('right button: down')
    elif event == cv2.EVENT_RBUTTONUP:
        print('right button: up')


img = cv2.imread('image/girl_image.jpeg')
cv2.namedWindow('img')
cv2.setMouseCallback('img', click_event_practice)
cv2.imshow('img', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
