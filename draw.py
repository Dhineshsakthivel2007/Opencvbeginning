import cv2 as cv
import numpy as np
blankimg=np.zeros((500,500,3), dtype='uint8')
cv.imshow('blank',blankimg)
'''blankimg[200:300,300:400]=0,255,0
cv.imshow('green',blankimg)
# draw rectangle
cv.rectangle(blankimg,(50,50),(250,250),(0,255,0),thickness=2)
cv.imshow('rectangele',blankimg)
# draw circle
cv.circle(blankimg,(blankimg.shape[1]//2,blankimg.shape[0]//2), 40 ,(0,0,255),thickness=2)
cv.imshow('circle',blankimg)
#draw line
cv.line(blankimg,(160,300),(blankimg.shape[1]//2,blankimg.shape[0]//2),(255,255,255),thickness=3)
cv.imshow('line',blankimg)
# write text'''
cv.putText(blankimg,'hello',(255,255),cv.FONT_HERSHEY_TRIPLEX,1.0,(0,255,0),2)
cv.imshow('text',blankimg)
key = cv.waitKey(0)
if key == ord('q'):
    cv.destroyAllWindows()