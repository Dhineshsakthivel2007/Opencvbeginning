import cv2 as cv
#matplot takes input as rgb but open cv takes input as bgr
import matplotlib.pyplot as plt
img=cv.imread(r'c:\Users\DHINESH\OneDrive\Pictures\mustang gt wall.jpg')
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
widht=200
height=300
reseize=cv.resize(img,(widht,height))
plt.imshow(reseize)
plt.show()
'''cv.imshow('color',reseize)
#bgr to hsv
hsv=cv.cvtColor(reseize,cv.COLOR_BGR2HSV)
cv.imshow('hsv',hsv)
#bgr to gray
reseizeimage=cv.resize(gray,(widht,height))
cv.imshow('gray',reseizeimage)
#bgr to l a b
lab=cv.cvtColor(reseize,cv.COLOR_BGR2LAB)
cv.imshow("lab",lab)
key=cv.waitKey(0) & 0xFF
if(key==ord('q')):
    cv.destroyAllWindows() '''
