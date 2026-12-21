# Mosquito Turret

Raspberry Pi 5 + Logitech Brio 100 + YOLO finds a target; PCA9685-driven MG90S pan-tilt servos aim; Class 2 (<1 mW) laser marks it.

## Where things live
- Code runs on the Pi ("Frank"): `ssh franklinkuo@Frank.local`, project at `~/mosquito_project` (venv: `source venv/bin/activate`).
- This folder is the GitHub clone (`franklinkuo-code/mosquito-turret`). Keep the Pi and GitHub in sync with `git push`/`git pull`.
- Plan artifacts on claude.ai: "Mosquito Turret Walkthrough", "Turret B1 Python Basics".

## Architecture
- Brain: `detect.py`, `find_target(frame) -> (x, y)` (1280x720 frame, origin top-left)
- Body: `calibrate.py`, `pixel_to_angle(x, y) -> (pan, tilt)`, `aim(pan, tilt)`
- Nervous system: `turret.py`, closed loop + Kalman filter, NCNN speed-up

## Rules
- Laser safety: laser OFF at startup, when idle and on any crash. Class 2 only. Glasses on.
- Servos get their own 5 V 3 A supply through the kill switch; the Pi shares ground only.
- Only one program can hold the camera: run `webcam-off` before Python camera scripts.
- Never commit `venv/`, `*.pt` weights or camera frames (see .gitignore).
- On the Pi use the plain venv (Pi OS blocks system pip); uv is optional there.
