from ultralytics import YOLO
import os
import cv2 as cv
model=YOLO("yolov8n.pt")
vidio=cv.VideoCapture(0)
count=0
while True:
    istrue,frame=vidio.read()
    recreated=model(frame)
    results=recreated[0].plot()
    cv.imshow("mark2",results)
    filename=rf"D:\opencvpython\a_{count}.jpg"
    success=cv.imwrite(filename,results)
    print("Saved:", filename, "Success:", success)
    count=count+1
    if cv.waitKey(1) & 0xFF==ord('q'):
         break
vidio.release()
cv.destroyAllWindows()