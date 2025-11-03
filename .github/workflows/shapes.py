import cv2
import numpy as np

img = np.zeros((500, 500, 3), np.uint8) 

cv2.line(img, (0,0), (500,500), (255,0,0), 3)
cv2.rectangle(img, (50,50), (300,300), (0,255,0), 2)
cv2.circle(img, (250,250), 100, (0,0,255), -1)
cv2.putText(img, "OpenCV", (50,450), cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 3)

cv2.imshow("Shapes", img)
cv2.waitKey(0)
