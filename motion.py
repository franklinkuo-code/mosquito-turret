import cv2

MIN_AREA = 800     # ignore blobs smaller than this (pixels)
THRESH = 25        # how much a pixel must change to count
LEARN = 0.05       # FIX 1: how fast the background learns (0-1)
SMOOTH = 0.3       # FIX 2: how much of the new point to use (0-1)
MAX_LOST = 15      # forget the target after this many frames without it (~0.5 s)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

bg = None          # FIX 1: background average (replaces prev)
sx = None          # FIX 2: smoothed target x
sy = None          # FIX 2: smoothed target y
lost = 0           # frames in a row with no target

while True:
    ok, frame = cap.read()
    if not ok:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    if bg is None:                                   # FIX 1: first frame becomes the background
        bg = gray.astype("float")
        continue
    cv2.accumulateWeighted(gray, bg, LEARN)          # FIX 1: background slowly learns the scene
    diff = cv2.absdiff(gray, cv2.convertScaleAbs(bg))  # FIX 1: compare to background, not last frame

    _, mask = cv2.threshold(diff, THRESH, 255, cv2.THRESH_BINARY)
    mask = cv2.dilate(mask, None, iterations=2)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)

    found = False
    if contours:
        big = max(contours, key=cv2.contourArea)
        if cv2.contourArea(big) > MIN_AREA:
            found = True
            x, y, w, h = cv2.boundingRect(big)
            cx, cy = x + w // 2, y + h // 2

            if sx is None:                           # FIX 2: first sighting, start there
                sx, sy = cx, cy
            sx = (1 - SMOOTH) * sx + SMOOTH * cx     # FIX 2: glide toward the new point
            sy = (1 - SMOOTH) * sy + SMOOTH * cy     # keep decimals: int() here stops up to 3 px short
            px, py = round(sx), round(sy)            # whole pixels, only for drawing and printing

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)     # red = raw centre
            cv2.circle(frame, (px, py), 10, (255, 0, 0), 2)     # FIX 2: blue = smoothed
            print("target", px, py)

    lost = 0 if found else lost + 1
    if lost > MAX_LOST:                              # target gone: don't glide from its old position
        sx = sy = None

    small = cv2.resize(frame, (960, 540))            # display only; tracking used full size
    small_mask = cv2.resize(mask, (960, 540))
    cv2.imshow("motion", small)
    cv2.imshow("mask", small_mask)
    cv2.moveWindow("motion", 0, 0)                   # left half of the screen
    cv2.moveWindow("mask", 960, 0)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()