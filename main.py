import cv2
import mediapipe as mp
import serial
import time

SERIAL_PORT = "COM3"
BAUD_RATE = 9600

arduino = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

cap = cv2.VideoCapture(0)

last_command = ""

def send_command(cmd):
    global last_command
    if cmd != last_command:
        arduino.write((cmd + "\n").encode())
        print(cmd)
        last_command = cmd

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    h, w, _ = frame.shape

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:

            lm = hand.landmark[9]
            cx, cy = int(lm.x*w), int(lm.y*h)

            if cx < w//3:
                send_command("LEFT")

            elif cx > 2*w//3:
                send_command("RIGHT")

            elif cy < h//3:
                send_command("UP")

            elif cy > 2*h//3:
                send_command("DOWN")

            else:
                send_command("STOP")

    cv2.imshow("Control", frame)

    if cv2.waitKey(1) == 27:
        break