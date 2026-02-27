from operator import length_hint

import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy
import pyautogui

##########################
wCam, hCam = 640, 480
frameR = 100  # Frame Reduction
smoothening = 7
#########################

# Scroll Settings
SCROLL_SPEED = 5       # Số đơn vị scroll mỗi lần
SCROLL_COOLDOWN = 0.15 # Giây giữa 2 lần scroll (càng nhỏ càng nhanh)

pTime = 0
plocX, plocY = 0, 0
clocX, clocY = 0, 0
lastScrollTime = 0

# Tính đường giữa của frame
frameMidY = hCam // 2  # = 240

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
detector = htm.HandDetector(maxHands=1)
wScr, hScr = autopy.screen.size()

pyautogui.FAILSAFE = False

while True:
    # 1. Find hand Landmarks
    success, img = cap.read()
    img = cv2.flip(img, 1)
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)

    mode = ""

    # Vẽ frame chính
    cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

    # Vẽ đường kẻ giữa frame (làm mốc up/down)
    cv2.line(img, (frameR, frameMidY), (wCam - frameR, frameMidY), (255, 255, 0), 1)

    # Label UP / DOWN nhẹ nhàng
    cv2.putText(img, "UP", (wCam - frameR + 5, frameMidY - 20),
                cv2.FONT_HERSHEY_PLAIN, 1.5, (0, 255, 255), 2)
    cv2.putText(img, "DOWN", (wCam - frameR + 5, frameMidY + 30),
                cv2.FONT_HERSHEY_PLAIN, 1.5, (0, 165, 255), 2)

    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]   # Ngón trỏ
        x2, y2 = lmList[12][1:]  # Ngón giữa
        x3, y3 = lmList[16][1:]  # Ngón áp út

        fingers = detector.fingersUp()

        # ── MOVE MODE: chỉ ngón trỏ ──
        if fingers[1] == 1 and fingers[2] == 0 and fingers[3] == 0:
            mode = "MOVE"

            x_mapped = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y_mapped = np.interp(y1, (frameR, hCam - frameR), (0, hScr))

            clocX = plocX + (x_mapped - plocX) / smoothening
            clocY = plocY + (y_mapped - plocY) / smoothening

            autopy.mouse.move(wScr - clocX, clocY)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        # ── CLICK MODE: ngón trỏ + giữa ──
        elif fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0:
            mode = "CLICK"

            length, img, lineInfo = detector.findDistance(8, 12, img)
            if length < 40:
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                autopy.mouse.click()

        # ── SCROLL MODE: 3 ngón ──
        elif fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 1:
            mode = "SCROLL"

            # Tính Y trung bình của 3 đầu ngón
            avg_y = (y1 + y2 + y3) // 3

            # Highlight 3 ngón
            cv2.circle(img, (x1, y1), 12, (0, 255, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 12, (0, 255, 255), cv2.FILLED)
            cv2.circle(img, (x3, y3), 12, (0, 255, 255), cv2.FILLED)

            # Vẽ chỉ báo vị trí tay so với đường giữa
            cv2.line(img, (frameR, avg_y), (wCam - frameR, avg_y), (0, 255, 255), 1)

            currentTime = time.time()
            if currentTime - lastScrollTime > SCROLL_COOLDOWN:

                if avg_y < frameMidY:
                    # Tay ở nửa TRÊN frame → Scroll UP
                    # Càng gần mép trên → càng nhanh
                    speed = int(np.interp(avg_y, [frameR, frameMidY], [SCROLL_SPEED * 10, SCROLL_SPEED]))
                    pyautogui.scroll(speed)

                else:
                    # Tay ở nửa DƯỚI frame → Scroll DOWN
                    # Càng gần mép dưới → càng nhanh
                    speed = int(np.interp(avg_y, [frameMidY, hCam - frameR], [SCROLL_SPEED, SCROLL_SPEED * 10]))
                    pyautogui.scroll(-speed)


                lastScrollTime = currentTime

    # ── Hiển thị Mode ──
    if mode:
        color_map = {
            "MOVE":   (255, 0, 255),
            "CLICK":  (0, 255, 0),
            "SCROLL": (0, 255, 255),
        }
        cv2.putText(img, f"Mode: {mode}", (20, 90),
                    cv2.FONT_HERSHEY_PLAIN, 2, color_map.get(mode, (255, 255, 255)), 2)

    # ── FPS ──
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int(fps)), (20, 50),
                cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

    cv2.imshow("Image", img)
    cv2.waitKey(1)