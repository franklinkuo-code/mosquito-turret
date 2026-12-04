# Mosquito turret

A Raspberry Pi 5 camera turret that uses YOLO to find a small target and points a Class 2 (<1 mW) aiming-laser dot at it.

- Brain: detect.py, find_target(frame) -> (x, y)
- Body: calibrate.py, pixel_to_angle(x, y) -> (pan, tilt)
- Nervous system: turret.py, closed-loop tracking with safety defaults
