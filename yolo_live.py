import cv2
import time
from ultralytics import YOLO

model = YOLO("yolo26n.pt")
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

count = 0
fps = 0
start =time.time()

while True:
    ok, frame = cap.read()
    if not ok:
        print("no frame. Webcam plugged in? webcam-off run?")
        break
    count += 1
    results = model(frame, classes=[67], conf=0.4, verbose=False)
    frame = results[0].plot()
    boxes = results[0].boxes
    if len(boxes) > 0:
        best = int(boxes.conf.argmax())          # most confident box
        x, y, bw, bh = boxes.xywh[best].tolist() # center x, center y, width, height
        x, y = int(x), int(y)
        cv2.circle(frame, (x, y), 8, (255, 0, 0), -1)
        print(x, y)
    if time.time() - start >= 1:
        fps = count
        count = 0
        start = time.time()

    h, w = frame.shape[:2]
    cv2.circle(frame, (w//2, h//2), 12, (0,0, 255), 2)
    cv2.putText(frame, f"{fps} fps", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,(0, 255, 0), 2)
    cv2.imshow("see", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()