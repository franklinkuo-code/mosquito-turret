# Y2: move one servo on PCA9685 channel 0 back and forth. Ctrl+C stops it.
# Before running: servo on channel 0, kill switch ON, nothing in the servo's way.
import time

CHANNEL = 0
CENTER = 90
SWING = 20       # degrees each side of center; small so it stays off the end stops
SWEEPS = 5       # about 4 s each, long enough to read the multimeter


def move(servo, start, end):
    """Go from start to end 1 degree at a time, so the servo doesn't jerk."""
    step = 1 if end >= start else -1
    for angle in range(start, end + step, step):
        servo.angle = angle
        time.sleep(0.05)


if __name__ == "__main__":
    from adafruit_servokit import ServoKit

    kit = ServoKit(channels=16)
    servo = kit.servo[CHANNEL]
    try:
        print("center (the first move can be a quick jump)")
        servo.angle = CENTER
        time.sleep(1)
        for i in range(SWEEPS):
            print(f"sweep {i + 1} of {SWEEPS}")
            move(servo, CENTER, CENTER + SWING)
            move(servo, CENTER + SWING, CENTER - SWING)
            move(servo, CENTER - SWING, CENTER)
    except KeyboardInterrupt:
        print("stopped")
    finally:
        servo.angle = None  # stop the signal, so the servo relaxes
        print("servo released")
