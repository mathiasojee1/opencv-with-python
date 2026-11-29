import cv2
import numpy
import random
import math

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found")
    exit()

colors = [
    (255, 255, 0),
    (255, 0, 255),
    (0, 255, 255),
    (0, 255, 0)
]

color_id = 0
particles = []
trail = []

previous = None
position = None

while True: 
    ret, frame, = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    if previous is None:
        previous = gray.copy()
        continue

    diff = cv2.absdiff(previous, gray)

    _, mask = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    biggest = None

    for contour in contours:
        if cv2.contourArea(contour) > 800:
            if biggest is None or (cv2.contourArea(contour) > cv2.contourArea(biggest)):
                biggest = contour

    if biggest is not None:
        M = cv2.moments(biggest)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            position = (cx, cy)
            trail.append(position)
            if len(trail) > 30:
                trail.pop(0)
            color = colors[color_id]
            for i in range(5):
                vx = random.randint(-5, 5)
                vy = random.randint(-5, 5)
                particles.append([cx, cy, vx, vy, 30, color])

            cv2.circle(frame, position, 10, color, -1)

    if len(trail) > 1:
        for i in range(1, len(trail)):
            cv2.line(frame, trail[i - 1], trail[i], colors[color_id], 3)

    new_particles = []
    for particle in particles:
        x, y, vx,vy, life, color = particle
        x = x + vx
        y = y + vy
        life = life - 1

        if life > 0:
            cv2.circle(frame, (x, y), 4, color, -1)
            new_particles.append([x, y, vx, vy, life, color])

    particles = new_particles
    previous = gray.copy()
    cv2.imshow("motion particle effect", frame)
    cv2.imshow("motion mask", mask)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("c"):
        color_id = (color_id + 1) % len(colors)

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()