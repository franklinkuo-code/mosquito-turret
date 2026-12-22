# Mosquito turret

A Raspberry Pi 5 camera turret that finds a small target with computer vision and points a Class 2 (<1 mW) aiming-laser dot at it. Version 1 tracks a stand-in object such as a bottle.

**Status:** live camera and motion tracking work. YOLO detection is next, then the pan-tilt servos and laser.

## How it works
| Stage | What it does | State |
|---|---|---|
| Brain | Camera frame to target (x, y) | Motion tracker works; YOLO `detect.py` next |
| Body | (x, y) to pan and tilt angles, servos aim the laser | Planned: `calibrate.py` |
| Nervous system | Closed-loop tracking with a Kalman filter | Planned: `turret.py` |

## Results so far
| Date | Result |
|---|---|
| 2026-12-20 | Camera raised from 5 to 30 fps at 1280x720. The default YUYV format is capped at 5 fps by USB 2.0 bandwidth, so capture uses MJPG. |
| 2026-12-20 | Motion tracker follows a moving bottle, using a running-average background and exponential smoothing. |

Known limits: the motion tracker merges a hand with the object it holds, and it loses objects that stop moving. YOLO should fix both.

## Hardware
Raspberry Pi 5, Logitech Brio 100 webcam, PCA9685 servo driver, two MG90S servos (pan and tilt), Class 2 laser.

## Run it (on the Pi)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python see.py      # live view with an fps counter
python motion.py   # motion tracker; press q to quit
```

## Safety design
- Class 2 laser only, off at startup, when idle and after any crash
- Servos have their own 5 V supply behind a hardware kill switch
