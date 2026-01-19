import cv2
img=cv2.imread('image/cardss.jpg')
copied_img=img.copy()

gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

ret, binary_otsu=cv2.threshold(gray,-1,225,cv2.THRESH_BINARY| cv2.THRESH_OTSU)
mode=cv2.RETR_LIST
contours,hierarchy =cv2.findContours(binary_otsu,mode,cv2.CHAIN_APPROX_NONE)
color=(0,0,225)
index=-1
thickness=2
area_suite=500

for cnt in contours:
    if cv2.contourArea(cnt)>area_suite:
        x,y,width,height=cv2.boundingRect(cnt)
        cv2.rectangle(copied_img,(x,y),(x+width,y+height),color,thickness)

cv2.drawContours(copied_img,cnt
                 ,index,color,thickness)
cv2.imshow('img',img)
#cv2.imshow('gray',gray)
#cv2.imshow('otsu',binary_otsu)
cv2.imshow('countour',copied_img)

cv2.waitKey(0)
cv2.destroyWindow()
