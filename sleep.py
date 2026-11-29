import cv2
import numpy as np
from pynput import mouse
import time

awake = False
transition = False
transition_start = 0

sleeping = False

width, height = 600, 500


def on_move(x, y):
    global awake, transition, transition_start, sleeping

    if not awake and not transition:
        sleeping = False
        transition = True
        transition_start = time.time()

start_time = time.time()

listener = mouse.Listener(on_move=on_move)
listener.start()

while True:
    canvas = np.ones((height, width, 3), dtype=np.uint8) * 255
    canvas[:] = (200, 100, 100)

    cv2.circle(canvas, (300, 250), 150, (0, 255, 255), -1)

    elapsed = time.time() - start_time

    if transition:
        t = min((time.time() - transition_start) / 0.5, 1)

        if t >= 1:
            transition = False
            awake = True
            start_time = time.time()

        eye_size = int(5 + 15 * t)

        cv2.ellipse(canvas, (245, 215), (20, eye_size), 0,0, 360, (0, 0, 0), -1)
        cv2.ellipse(canvas, (355, 215), (20, eye_size), 0, 0, 360, (0, 0, 0), -1)

        cv2.ellipse(canvas, (300, 270), (70, 45),  0, 0, 180, (0, 0, 0), 8)

    elif sleeping:
        t = min((time.time() - transition_start) / 0.5, 1)

        if t >= 1:
            sleeping = False
            awake = False
            start_time = time.time()

        eye_size = int(20 - 15 * t)

        cv2.ellipse(canvas, (245, 215), (20, eye_size), 0, 0, 360, (0, 0, 0), -1)
        cv2.ellipse(canvas, (355, 215), (20, eye_size), 0, 0, 360, (0, 0, 0), -1)

        cv2.line(canvas, (380, 300), (215, 300), (0, 0, 0), 5)

    elif awake:
        if elapsed >= 3:
            sleeping = True
            transition_start = time.time()

        cv2.circle(canvas, (245, 215), 20, (0, 0, 0), -1)
        cv2.circle(canvas, (355, 215), 20, (0, 0, 0), -1)

        cv2.ellipse(canvas, (300, 270), (70, 45),  0, 0, 180, (0, 0, 0), 8)

        cv2.putText(canvas, "Awake!", (240, 470), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    else:
        cv2.line(canvas, (225, 215), (265, 215), (0, 0, 0), 5)
        cv2.line(canvas, (335, 215), (375, 215), (0, 0, 0), 5)

        cv2.line(canvas, (380, 300), (215, 300), (0, 0, 0), 5)

        cv2.putText(canvas, "Sleeping...", (220, 470), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    cv2.imshow("My Face", canvas)

    if cv2.waitKey(30) & 0xFF == 27:
        break

listener.stop()
cv2.destroyAllWindows()