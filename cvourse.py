import cv2 as cv
img=cv.imread(r'C:\Users\DHINESH\OneDrive\Pictures\sanjayedge.jpg')
width=200
height=300
reseize=cv.resize(img,(width,height))
rectangleimg=reseize.copy()
changeimg=cv.rectangle(rectangleimg,(50,50),(150,200),(255,0,255),thickness=4,lineType=cv.LINE_8)
text="sanjay"
imgtext=changeimg.copy()
fontScale=2
fontFace=cv.FONT_HERSHEY_PLAIN
fontColor=(0,255,0)
fontTickness=3
cv.putText(imgtext,text,(10,30),fontFace,fontScale,fontColor,fontTickness,lineType=cv.LINE_AA)
cv.imshow("line img",imgtext)
cv.waitKey(0)
cv.destroyAllWindows()