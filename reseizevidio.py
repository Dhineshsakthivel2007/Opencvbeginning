import cv2
#for recorded vidio
def rescaleframe(frame,scale=0.75):
   width=int(frame.shape[1]*scale)
   height=int(frame.shape[0]*scale)
   dimensions=(width,height)
   return cv2.resize(frame,dimensions,interpolation=cv2.INTER_AREA)
# for live vidios to change reslouation use this function
'''def changeRes(width,height):
    vidio.set(3,width)
    vidio.set(4,height)'''
vidio=cv2.VideoCapture(0)
#changeRes(320,650)
while True:
   isTrue,frame=vidio.read()
   reseized_frame=rescaleframe(frame)
   cv2.imshow('reseizedvidio',reseized_frame)
   if cv2.waitKey(5) & 0xFF==ord('q'):
       break
vidio.release()
cv2.destroyAllWindows()
   