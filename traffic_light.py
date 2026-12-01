import cv2
import numpy as np

frame = 255 * np.ones((500, 300, 3), dtype="uint8")

cv2.rectangle(frame, (90, 30), (210, 420), (0, 0, 0), 5)

cv2.circle(frame, (150, 100), 45, (0, 0, 255), -1)  
cv2.circle(frame, (150, 225), 45, (0, 255, 255), -1) 
cv2.circle(frame, (150, 350), 45, (0, 255, 0), -1) 

cv2.imshow("traffic light", frame)

cv2.waitKey(0)
cv2.destroyAllWindows()