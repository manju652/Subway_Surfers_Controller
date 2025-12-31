import cv2
import mediapipe as mp
import numpy as np
import pyautogui

pyautogui.FAILSAFE = False

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)

screen_w, screen_h = pyautogui.size()

def fingers_up(lm):
    tips = [8, 12, 16, 20]
    count = 0
    for tip in tips:
        if lm[tip].y < lm[tip - 2].y:
            count += 1
    return count

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_lm in result.multi_hand_landmarks:
            lm = hand_lm.landmark
            finger_count = fingers_up(lm)

            index_x = int(lm[8].x * w)

            if finger_count == 0:
                pyautogui.press("down")
                action = "ROLL"

            elif finger_count == 5:
                pyautogui.press("up")
                action = "JUMP"

            elif finger_count == 1:
                if index_x < w // 3:
                    pyautogui.press("left")
                    action = "LEFT"
                elif index_x > 2 * w // 3:
                    pyautogui.press("right")
                    action = "RIGHT"
                else:
                    action = "CENTER"

            else:
                action = "IDLE"

            cv2.putText(frame, action, (30, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

            mp_draw.draw_landmarks(
                frame, hand_lm, mp_hands.HAND_CONNECTIONS
            )

    cv2.imshow("Subway Surfers Virtual Controller", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
