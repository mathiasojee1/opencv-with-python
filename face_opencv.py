import cv2
import numpy as np
import math
import random
import time

# Window size
WIDTH = 900
HEIGHT = 650

# Face position
CX = WIDTH // 2
CY = HEIGHT // 2

# Current expression
expression = "happy"

# Animation variables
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

    cv2.line(
        frame,
        left_start,
        left_end,
        (50, 35, 30),
        10
    )

    cv2.line(
        frame,
        right_start,
        right_end,
        (50, 35, 30),
        10
    )

def draw_face(frame, expression, blink_amount, tongue_amount=0, brow_amount=0):
    # -----------------------------
    # Background
    # -----------------------------
    frame[:] = (25, 25, 35)

    # -----------------------------
    # Glow behind face
    # -----------------------------
    for radius in range(230, 190, -5):
        alpha = (230 - radius) / 100
        overlay = frame.copy()

        cv2.circle(
            overlay,
            (CX, CY),
            radius,
            (80, 120, 180),
            -1
        )


        frame[:] = cv2.addWeighted(
            overlay, 0.02, frame, 0.98, 0
        )

    # -----------------------------
    # Hair
    # -----------------------------
    cv2.ellipse(
        frame,
        (CX, CY - 40),
        (215, 230),
        0,
        180,
        360,
        (40, 35, 30),
        -1
    )

    # -----------------------------
    # Face
    # -----------------------------
    cv2.ellipse(
        frame,
        (CX, CY),
        (190, 220),
        0,
        0,
        360,
        (210, 170, 130),
        -1
    )

    # -----------------------------
    # Ears
    # -----------------------------
    cv2.ellipse(
        frame,
        (CX - 190, CY),
        (35, 60),
        0,
        0,
        360,
        (190, 145, 110),
        -1
    )

    cv2.ellipse(
        frame,
        (CX + 190, CY),
        (35, 60),
        0,
        0,
        360,
        (190, 145, 110),
        -1
    )
    # -----------------------------
    # Eyebrows
    # -----------------------------

    draw_eyebrows(frame, expression, brow_amount)

    # -----------------------------
    # Eyes
    # -----------------------------
    eye_y = CY - 20

    left_eye = (CX - 80, eye_y)
    right_eye = (CX + 80, eye_y)

    # Blink animation
    if blink_amount > 0:
        cv2.line(
            frame,
            (left_eye[0] - 35, eye_y),
            (left_eye[0] + 35, eye_y),
            (40, 30, 25),
            max(2, int(blink_amount))
        )

        cv2.line(
            frame,
            (right_eye[0] - 35, eye_y),
            (right_eye[0] + 35, eye_y),
            (40, 30, 25),
            max(2, int(blink_amount))
        )

    else:
        for eye in [left_eye, right_eye]:
            # Eye white
            cv2.ellipse(
                frame,
                eye,
                (42, 30),
                0,
                0,
                360,
                (245, 245, 245),
                -1
            )
            # Iris
            cv2.circle(
                frame,
                eye,
                18,
                (70, 100, 130),
                -1
            )
            # Pupil
            cv2.circle(
                frame,
                eye,
                9,
                (10, 10, 10),
                -1
            )
            # Eye shine
            cv2.circle(
                frame,
                (eye[0] - 4, eye[1] - 5),
                4,
                (255, 255, 255),
                -1
            )
    # -----------------------------
    # Nose
    # -----------------------------
    cv2.line(
        frame,
        (CX, CY - 10),
        (CX - 12, CY + 55),
        (130, 90, 70),
        6
    )
    cv2.ellipse(
        frame,
        (CX, CY + 55),
        (22, 10),
        0,
        0,
        180,
        (130, 90, 70),
        4
    )
    # -----------------------------
    # Mouth
    # -----------------------------

    if expression == "happy":
        cv2.ellipse(
            frame,
            (CX, CY + 105),
            (75, 45),
            0,
            0,
            180,
            (100, 40, 45),
            -1
        )
        # Teeth
        cv2.ellipse(
            frame,
            (CX, CY + 102),
            (60, 25),
            0,
            0,
            180,
            (245, 245, 245),
            -1
        )
    elif expression == "sad":
        cv2.ellipse(
            frame,
            (CX, CY + 140),
            (65, 35),
            180,
            0,
            180,
            (100, 40, 45),
            5
        )
    elif expression == "angry":
        cv2.line(
            frame,
            (CX - 60, CY + 120),
            (CX + 60, CY + 120),
            (80, 35, 40),
            8
        )
    elif expression == "surprised":
        cv2.ellipse(
            frame,
            (CX, CY + 110),
            (38, 55),
            0,
            0,
            360,
            (80, 35, 40),
            -1
        )
    elif expression == "tongue_out":
        # Mouth
        cv2.ellipse(
            frame,
            (CX, CY + 105),
            (75, 45),
            0,
            0,
            180,
            (100, 40, 45),
            -1
        )

        # Tongue moves downward based on tongue_amount
        tongue_y = CY + 150 + tongue_amount

        cv2.ellipse(
            frame,
            (CX, tongue_y),
            (28, 45),
            0,
            0,
            360,
            (200, 50, 50),
            -1
        )

        # Tongue line
        cv2.line(
            frame,
            (CX, tongue_y - 20),
            (CX, tongue_y + 25),
            (150, 40, 40),
            3
        )
    # -----------------------------
    # Cheeks
    # -----------------------------
    cv2.circle(
        frame,
        (CX - 125, CY + 65),
        18,
        (180, 105, 105),
        -1
    )

    cv2.circle(
        frame,
        (CX + 125, CY + 65),
        18,
        (180, 105, 105),
        -1
    )
    # -----------------------------
    # Title
    # -----------------------------
    cv2.putText(
        frame,
        "OPEN CV ANIMATED FACE",
        (245, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (180, 220, 255),
        2
    )
    # -----------------------------
    # Current expression
    # -----------------------------
    cv2.putText(
        frame,
        "Expression: " + expression.upper(),
        (25, HEIGHT - 55),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (200, 200, 200),
        2
    )
    # -----------------------------
    # Controls
    # -----------------------------
    cv2.putText(
        frame,
        "H Happy | S Sad | A Angry | U Surprised | T Tongue Out | B Blink | W Wink | ESC Exit",
        (25, HEIGHT - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (150, 150, 150),
        1
    )
# ==========================================
# MAIN PROGRAM
# ==========================================

while True:
    frame = np.zeros(
        (HEIGHT, WIDTH, 3),
        dtype=np.uint8
    )

    draw_face(
        frame,
        expression,
        blink
    )

    cv2.imshow(
        "OpenCV Animated Face",
        frame
    )

    key = cv2.waitKey(30) & 0xFF

    # Exit
    if key == 27:
        break

    # Expressions
    elif key == ord("h"):
        expression = "happy"
    elif key == ord("s"):
        expression = "sad"
    elif key == ord("a"):
        expression = "angry"
    elif key == ord("u"):
        expression = "surprised"
    elif key == ord("t"):
        expression = "tongue_out"
    # Blink
    elif key == ord("b"):
        for i in range(1, 31):
            frame = np.zeros(
                (HEIGHT, WIDTH, 3),
                dtype=np.uint8
            )

            draw_face(
                frame,
                expression,
                i
            )

            cv2.imshow(
                "OpenCV Animated Face",
                frame
            )
            cv2.waitKey(20)

        for i in range(30, 0, -1):
            frame = np.zeros(
                (HEIGHT, WIDTH, 3),
                dtype=np.uint8
            )

            draw_face(
                frame,
                expression,
                i
            )

            cv2.imshow(
                "OpenCV Animated Face",
                frame
            )
            cv2.waitKey(20)

    elif key == ord("r"):
            for i in range(30, 0, -1):
                frame = np.zeros(
                    (HEIGHT, WIDTH, 3),
                    dtype=np.uint8
                )
    
                draw_face(
                    frame,
                    expression,
                    i
                )
    
                cv2.imshow(
                    "OpenCV Animated Face",
                    frame
                )
                cv2.waitKey(20)

    elif key == ord("w"):

        # Eyebrow goes up
        for i in range(0, 35, 3):
            frame = np.zeros(
                (HEIGHT, WIDTH, 3),
                dtype=np.uint8
            )

            draw_face(
                frame,
                expression,
                blink,
                0,
                i
            )

            cv2.imshow(
                "OpenCV Animated Face",
                frame
            )

            cv2.waitKey(30)

        # Hold it up
        cv2.waitKey(200)

        # Eyebrow comes back down
        for i in range(35, -1, -3):
            frame = np.zeros(
                (HEIGHT, WIDTH, 3),
                dtype=np.uint8
            )

            draw_face(
                frame,
                expression,
                blink,
                0,
                i
            )

            cv2.imshow(
                "OpenCV Animated Face",
                frame
            )

            cv2.waitKey(30)

cv2.destroyAllWindows()