from ultralytics import YOLO

# NCNN copy of yolo26n.pt, about 5x faster on the Pi. If the folder is missing, make it with:
# yolo export model=yolo26n.pt format=ncnn imgsz=384,640
model = YOLO("yolo26n_ncnn_model", task="detect")
def find_target(frame):

    results = model(frame, classes=[67], conf=0.4, imgsz=[384, 640], verbose=False)
    boxes = results [0].boxes
    if len(boxes) == 0:
        return None
    best =int(boxes.conf.argmax())
    x,y,wh,hk = boxes.xywh[best].tolist()
    return int(x), int(y)

if __name__ == "__main__":
    import cv2
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    # Fill the monitor. Only the display is scaled, so (x, y) stays in 1280x720 pixels
    cv2.namedWindow("detect", cv2.WINDOW_NORMAL)
    cv2.setWindowProperty("detect", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    while True:
        # Skip 2 of every 3 camera frames: 30 fps becomes 10, so the chip can rest
        cap.grab()
        cap.grab()
        ok, frame = cap.read()
        if not ok:
            print("no frame. Run webcam-off?")
            break
        target = find_target(frame)
        print(target)
        if target is not None:
            cv2.circle(frame, target, 8, (255, 0, 0), -1)
        cv2.imshow("detect", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()