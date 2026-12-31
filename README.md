# Mosquito turret

A Raspberry Pi 5 camera turret that finds a small target with computer vision and points a Class 2 (<1 mW) aiming-laser dot at it. Version 1 tracks a stand-in object such as a bottle.

**Status (2026-12-30):** the camera, motion tracker and YOLO phone detection work. One servo turns under Python control. The pan-tilt mount is next, then the laser.

![First servo test: Raspberry Pi 5, PCA9685 driver, MG90S servo and kill switch](docs/servo-bench.jpg)

## How it works
| Stage | What it does | State |
|---|---|---|
| Brain | Camera frame to target (x, y) | Works: `detect.py` finds a phone with YOLO |
| Body | (x, y) to pan and tilt angles, servos aim the laser | One servo moves (`servo_test.py`); mount and `calibrate.py` next |
| Nervous system | Closed-loop tracking with a Kalman filter | Planned: `turret.py` |

## Mechanical design
![CAD of the pan-tilt mount](cad/turret.png)

A 12 x 10 in plywood base with a fixed webcam post and a two-servo pan-tilt head, made with hand tools (no 3D printing). Not built yet.

- [3D model and demo](https://claude.ai/artifact/JctZCJVxPT7AgzdZDDhaf1) (modeled with Claude 3D Builds)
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
| 2026-12-23 | YOLO phone detection at 9.8 fps for 10 minutes, 52.1 C peak chip temperature (NCNN, capped at 10 fps). |
| 2026-12-30 | First servo driven from Python through the PCA9685. The supply held about 5.4 V while it moved. |

Known limits: the motion tracker merges a hand with the object it holds, and it loses objects that stop moving. YOLO detection was added to fix both.

**Power fault found on 2026-12-30:** the servo ignored commands because 5 V stopped between the driver board's input terminal and its servo pins, on both boards tested. Readings and the workaround are in [docs/wiring.md](docs/wiring.md). The cause is not confirmed.

![Driver board with 5 V fed to the side V+ pin](docs/servo-driver.jpg)

## Hardware
Raspberry Pi 5, Logitech Brio 100 webcam, PCA9685 servo driver, two MG90S servos (pan and tilt), Class 2 laser.

## Run it (on the Pi)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python see.py      # live view with an fps counter
python motion.py   # motion tracker; press q to quit
python detect.py   # YOLO phone detection (needs the NCNN model, see the file)
python servo_test.py   # sweeps one servo on channel 0
```

## Safety design
- Class 2 laser only, off at startup, when idle and after any crash
- Servos have their own 5 V supply behind a hardware kill switch
