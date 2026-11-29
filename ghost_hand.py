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