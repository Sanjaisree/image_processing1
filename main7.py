import cv2
import os
img=cv2.imread("image/girl_image.jpeg")
print(img.shape)
img=cv2.line(img,(0,0),(427,640),(0,0,255),5)
img=cv2.arrowedLine(img,(0,100),(100,300),(0,255,0),10)
img=cv2.rectangle(img,(100,100),(200,200),(255,0,0),10)
img=cv2.rectangle(img,(300,250),(400,400),(125,125,125),-1)
img=cv2.circle(img,(550,300),40,(255,255,255),5)
img=cv2.circle(img,(250,450),10,(100,100,100),-1)

center=(200,500)
axes=(100,50)
img=cv2.ellipse(img,center,axes,0,0,360,(255,255,255),5)
font=cv2.FONT_HERSHEY_SCRIPT_SIMPLEX
font2=cv2.QT_FONT_BLACK
img=cv2.putText(img,"pooja",(10,300),font,2,(0,0,0),5,cv2.LINE_AA)
img=cv2.putText(img,"udaya",(10,400),font2,2,(255,255,255),5,cv2.LINE_AA)

cv2.imshow("potti image",img)
cv2.waitKey(0)
cv2.destroyWindow()