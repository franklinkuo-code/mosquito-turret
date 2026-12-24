from ultralytics import YOLO

model = YOLO("yolo26n.pt")
def find_target(frame):

    results = model(frame, classes =[67], conf=0.4, verbose = False)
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
    while True:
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