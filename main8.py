import cv2
import os

cap = cv2.VideoCapture(0)

height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
fps = cap.get(cv2.CAP_PROP_FPS)*2
print(height, width, fps)

while(cap.isOpened()):
    ret,frame=cap.read()
    if ret==True:
        font =cv2.FONT_HERSHEY_SCRIPT_SIMPLEX
        text = 'width:'+str(width)+' height:'+str(height)
        font2 = cv2.QT_FONT_BLACK
        frame = cv2.putText(frame,text,(0,50),font,2,(0,0,255),2,cv2.LINE_AA)
        frame= cv2.putText(frame, "sanjai", (10, 400), font2, 2, (0, 250,100), 5, cv2.LINE_AA)
        cv2.imshow("webcam",frame)
        if cv2.waitKey(10)==ord('q'):
            break