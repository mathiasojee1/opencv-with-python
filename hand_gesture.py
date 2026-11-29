import cv2
import mediapipe as mp
import numpy as np

# -----------------------------
# CAMERA
# -----------------------------
cap = cv2.VideoCapture(0)

# -----------------------------
# MEDIAPIPE HANDS
# -----------------------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# -----------------------------
# DRAWING SETTINGS
# -----------------------------
canvas = None

color = (255, 0, 255)  # Purple in BGR
thickness = 8

previous_x = None
previous_y = None


# -----------------------------
# CHECK WHICH FINGERS ARE UP
# -----------------------------
def fingers_up(landmarks):
    fingers = []

    # Index finger
    if landmarks[8].y < landmarks[6].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Middle finger
    if landmarks[12].y < landmarks[10].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Ring finger
    if landmarks[16].y < landmarks[14].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Pinky
    if landmarks[20].y < landmarks[18].y:
        fingers.append(1)
    else:
        fingers.append(0)

    return fingers


# -----------------------------
# MAIN LOOP
# -----------------------------
while True:

    success, frame = cap.read()

    if not success:
        print("Could not access camera.")
        break

    # Mirror the camera
    frame = cv2.flip(frame, 1)

    # Create canvas once
    if canvas is None:
        canvas = np.zeros_like(frame)

    # Convert BGR -> RGB for MediaPipe
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect hands
    result = hands.process(rgb)

    # -----------------------------
    # HAND DETECTION
    # -----------------------------
    if result.multi_hand_landmarks:

        for hand_landmarks in result.multi_hand_landmarks:

            # Draw hand skeleton
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            fingers = fingers_up(landmarks)

            index_up = fingers[0]
            middle_up = fingers[1]

            # Index fingertip
            index_tip = landmarks[8]

            h, w, _ = frame.shape

            x = int(index_tip.x * w)
            y = int(index_tip.y * h)

            # -----------------------------
            # DRAW ONLY WITH INDEX FINGER
            # -----------------------------
            if index_up and not middle_up:

                # Show drawing point
                cv2.circle(
                    frame,
                    (x, y),
                    10,
                    color,
                    -1
                )

                # Draw line from previous position
                if previous_x is not None and previous_y is not None:

                    cv2.line(
                        canvas,
                        (previous_x, previous_y),
                        (x, y),
                        color,
                        thickness
                    )

                # Save current position
                previous_x = x
                previous_y = y

            else:
                # Stop drawing
                previous_x = None
                previous_y = None

    else:
        # No hand detected
        previous_x = None
        previous_y = None

    # -----------------------------
    # COMBINE CAMERA + CANVAS
    # -----------------------------

    gray_canvas = cv2.cvtColor(
        canvas,
        cv2.COLOR_BGR2GRAY
    )

    _, mask = cv2.threshold(
        gray_canvas,
        10,
        255,
        cv2.THRESH_BINARY
    )

    # Inverted mask
    mask_inv = cv2.bitwise_not(mask)

    # Camera background
    frame_bg = cv2.bitwise_and(
        frame,
        frame,
        mask=mask_inv
    )

    # Drawing foreground
    canvas_fg = cv2.bitwise_and(
        canvas,
        canvas,
        mask=mask
    )

    # Combine them
    output = cv2.add(
        frame_bg,
        canvas_fg
    )

    # -----------------------------
    # INSTRUCTIONS BOX
    # -----------------------------

    cv2.rectangle(
        output,
        (0, 0),
        (520, 85),
        (0, 0, 0),
        -1
    )

    cv2.putText(
        output,
        "INDEX = DRAW",
        (10, 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.putText(
        output,
        "C = CLEAR | R = RED | B = BLUE",
        (10, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    cv2.putText(
        output,
        "P = PURPLE | S = REVERT | Q = QUIT",
        (10, 72),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    # -----------------------------
    # SHOW WINDOW
    # -----------------------------

    cv2.imshow(
        "Gesture Paint",
        output
    )

    # Read keyboard
    key = cv2.waitKey(1) & 0xFF

    # Quit
    if key == ord("q"):
        break

    # Clear canvas
    elif key == ord("c"):
        canvas = np.zeros_like(frame)

    # Red
    elif key == ord("r"):
        color = (0, 0, 255)

    # Blue
    elif key == ord("b"):
        color = (255, 0, 0)

    # Purple
    elif key == ord("p"):
        color = (255, 0, 255)

    elif key == ord("s"):
        canvas = np.zeros_like(frame)
        output = frame.copy()


# -----------------------------
# CLEAN UP
# -----------------------------
cap.release()
cv2.destroyAllWindows()