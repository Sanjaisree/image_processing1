import cv2
import os
print(os.getcwd())
print(cv2.__version__)
img1= cv2.imread("image/kpr_img.jpeg")
re_img1= cv2.resize(img1,None,fx=0.5,fy=0.5)
cv2.imshow("image/kpr_img.jpeg",re_img1)
cv2.waitKey(0)
cv2.destroyWindow()