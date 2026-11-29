import cv2
import numpy as np
import time

WIDTH, HEIGHT = 1000, 500

canvas = np.ones((HEIGHT, WIDTH, 3), dtype=np.uint8) * 255

pressed_button = None

CX = WIDTH // 2
CY = HEIGHT // 2

expression = "happy"

blink = 0
blink_direction = 1
start_time = time.time()

def draw_eyebrows(frame, expression, brow_amount=0):

    if expression == "angry":
        left_start = (CX - 120, CY - 75 - brow_amount)
        left_end = (CX - 40, CY - 95 - brow_amount)

        right_start = (CX + 40, CY - 95)
        right_end = (CX + 120, CY - 75)

    elif expression == "sad":
        left_start = (CX - 120, CY - 90 - brow_amount)
        left_end = (CX - 40, CY - 70 - brow_amount)

        right_start = (CX + 40, CY - 70)
        right_end = (CX + 120, CY - 90)

    else:
        left_start = (CX - 120, CY - 80 - brow_amount)
        left_end = (CX - 40, CY - 85 - brow_amount)

        right_start = (CX + 40, CY - 85)
        right_end = (CX + 120, CY - 80)

    cv2.line(frame, left_start, left_end, (50, 35, 30), 10)

    cv2.line(frame, right_start, right_end, (50, 35, 30), 10)

def button(canvas, x1, y1, x2, y2, text, pressed):
    offset = 5 if pressed else 0

    cv2.rectangle(canvas, (x1 + 4, y1 + 4), (x2 + 4, y2 + 4), (150, 150, 150), -1)

    cv2.rectangle(canvas, (x1, y1 + offset), (x2, y2 + offset), (50, 50, 50), -1)

    cv2.rectangle(canvas, (x1, y1 + offset), (x2, y2 + offset), (0, 0, 0), 2)

    cv2.putText(canvas, text, (x1 + 20, y1 + 35 + offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)


def click(event, x, y, flags, param):
    global pressed_button

    if event == cv2.EVENT_LBUTTONDOWN:

        if 50 <= x <= 200 and 400 <= y <= 450:
            pressed_button = "HAPPY"

        elif 250 <= x <= 400 and 400 <= y <= 450:
            pressed_button = "SAD"

        elif 450 <= x <= 600 and 400 <= y <= 450:
            pressed_button = "ANGRY"

        elif 650 <= x <= 800 and 400 <= y <= 450:
            pressed_button = "QUIT"

    elif event == cv2.EVENT_LBUTTONUP:

        if pressed_button == "HAPPY":
            print("HAPPY clicked!")

        elif pressed_button == "SAD":
            print("SAD clicked!")

        elif pressed_button == "ANGRY":
            print("ANGRY clicked!")

        elif pressed_button == "QUIT":
            print("QUIT clicked!")
            cv2.destroyAllWindows()
            exit()

        pressed_button = None


cv2.namedWindow("Buttons")
cv2.setMouseCallback("Buttons", click)


while True:
    canvas[:] = 255

    draw_face(frame, expression, blink)

    button(canvas, 50, 400, 200, 450, "HAPPY", pressed_button == "HAPPY")

    button(canvas, 250, 400, 400, 450, "SAD", pressed_button == "SAD")

    button(canvas, 450, 400, 600, 450, "ANGRY", pressed_button == "ANGRY")

    button(canvas, 650, 400, 800, 450, "QUIT",  pressed_button == "QUIT")

    cv2.imshow("Buttons", canvas)

    if cv2.waitKey(30) & 0xFF == 27:
        break


cv2.destroyAllWindows()