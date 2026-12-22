# Mosquito turret

A Raspberry Pi 5 camera turret that finds a small target with computer vision and points a Class 2 (<1 mW) aiming-laser dot at it. Version 1 tracks a stand-in object such as a bottle.

**Status:** live camera and motion tracking work. YOLO detection is next, then the pan-tilt servos and laser.

## How it works
| Stage | What it does | State |
|---|---|---|
| Brain | Camera frame to target (x, y) | Motion tracker works; YOLO `detect.py` next |
| Body | (x, y) to pan and tilt angles, servos aim the laser | Planned: `calibrate.py` |
| Nervous system | Closed-loop tracking with a Kalman filter | Planned: `turret.py` |

## Mechanical design
![CAD of the pan-tilt mount](cad/turret.png)

A 12 x 10 in plywood base with a fixed webcam post and a two-servo pan-tilt head, made with hand tools (no 3D printing). Not built yet.

- [3D model, demo and build steps](https://claude.ai/artifact/JctZCJVxPT7AgzdZDDhaf1) (modeled with Claude 3D Builds)
- `cad/turret.step`: open in SolidWorks. `cad/drill-template.pdf`: print at 100% and check the scale bar before drilling

| Checked in CAD, 2026-12-22 | Result | Method |
|---|---|---|
| Collisions, pan +/-90 deg and tilt +/-30 deg | none | exact solid check over the full range |
| Head in the camera's view | no, 30 mm below it at worst | calculated from a 58 deg diagonal lens |
| Backward push on the webcam that starts it tipping | about 12 N (2.7 lbf) | physics simulation |

These are design numbers, not measurements. Bracket and PCA9685 sizes are estimates until measured.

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
