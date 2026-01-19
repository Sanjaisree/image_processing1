import cv2
import os
print(os.getcwd())
print(cv2.__version__)
img1= cv2.imread("image/game.jpeg")

img1=cv2.resize(img1,None,fx=0.5,fy=0.5)
img_leftright=cv2.flip(img1,1)
img_topbottom=cv2.flip(img1,0)
img_lrtd=cv2.flip(img1,-1)

cv2.imshow("orginal image",img1)
cv2.imshow("left to right rotated image",img_leftright)
cv2.imshow("top to bottom rotated image",img_topbottom)
cv2.imshow("left-right,top-bottom symentric",img_lrtd)
cv2.waitKey(0)
cv2.destroyWindows()