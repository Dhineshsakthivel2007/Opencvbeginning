from ultralytics import YOLO
import cv2 as cv
#enter your trained model
model=YOLO()
vidio=cv.VideoCapture(0)
if not vidio.isOpened():
    print('error in loading vidio')
while True:
    if not True:
        print("error in display vidio")
    isTrue,frame=vidio.read()
    results = model(frame)
    annotated_frame = results[0].plot()
    cv.imshow("detection",annotated_frame)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break
vidio.release()
cv.destroyAllWindows()