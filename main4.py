import cv2
import os
print(os.getcwd())
print(cv2.__version__)
img1= cv2.imread("image/game.jpeg")

(h,w)=img1.shape[0:2]
center= (w//2,h//2)
angle=180
scale=0.5

rot_mat=cv2.getRotationMatrix2D(center,angle,scale)
rot_img=cv2.warpAffine(img1,rot_mat,(w,h))

cv2.imshow('rotated image',rot_img)
cv2.waitKey()
cv2.destroyWindow()