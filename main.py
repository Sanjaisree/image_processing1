import cv2
import os
#import os
# print (os.getcwd())
#os.chdir('C:\Users\hp\Pictures')
print(os.getcwd())
print(cv2.__version__)

img1= cv2.imread("image/girl_image.jpeg")
img2= cv2.imread("image/girl_image.jpeg",0)

if img1 is None:
    print("error:no image found")
else:
    print(f"shap of image loaded:{img1.shape}")

cv2.imshow("image/girl_image.jpeg",img1)
cv2.imshow("image/girl_image.jpeg",img2)
cv2.waitKey(0)
cv2.destroyWindows()

