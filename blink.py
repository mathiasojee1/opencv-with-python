import cv2
import numpy as np
import time

width, height = 600, 500

blink = False
last_blink = time.time()

while True:
    img = np.ones((height, width, 3), dtype=np.uint8) * 255

    cv2.circle(img, (300, 250), 150, (0, 255, 255), -1)

    if time.time() - last_blink > 1:
        blink = True
        last_blink = time.time()

    else:
        blink = False

    if not blink:
        cv2.circle(img, (245, 215), 20, (0, 0, 0), -1)
        cv2.circle(img, (355, 215), 20, (0, 0, 0), -1)

    else:
        cv2.line(img, (225, 215), (265, 215), (0, 0, 0), 5)
        cv2.line(img, (335, 215), (375, 215), (0, 0, 0), 5)

    cv2.ellipse(img, (300, 270), (70, 45), 0, 0, 180, (0, 0, 0), 8)

    cv2.putText(img, "Have a happy day!", (150, 470), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    cv2.imshow("Blinking Happy Face", img)

    if cv2.waitKey(30) & 0xFF == ord("q"):
        break