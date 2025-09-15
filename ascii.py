import cv2
import os
import sys
import time

ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_frame(frame, new_width=100):
    height, width = frame.shape
    ratio = height / width
    new_height = int(new_width * ratio * 0.55)
    return cv2.resize(frame, (new_width, new_height))

def frame_to_ascii(frame, new_width=100):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = resize_frame(gray, new_width)

    ascii_image = ""
    for row in gray:
        for pixel in row:
            ascii_image += ASCII_CHARS[pixel // 25]
        ascii_image += "\n"
    return ascii_image

def video_to_ascii(video_path, new_width=100):
    cap = cv2.VideoCapture(video_path)

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = 1 / fps if fps > 0 else 1/30

    sys.stdout.write("\x1b[2J")  # limpiar pantalla al inicio

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        ascii_frame = frame_to_ascii(frame, new_width)

        sys.stdout.write("\x1b[H")  # cursor al inicio
        sys.stdout.write(ascii_frame)
        sys.stdout.flush()

        time.sleep(delay)

    cap.release()

video_to_ascii("video2.mp4", new_width=70)
