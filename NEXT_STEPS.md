# Next steps (updated 2026-12-20)

Status 2026-12-20: B2 done. see.py + motion.py pushed (a012530); motion.py 960x540 display resize still uncommitted on the Pi. On the Pi, a hello.py edit and .vscode/settings.json are not committed yet (user chose not to push).
Laptop: VS Code + Remote-SSH + Python extension installed; `ssh frank` alias in ~/.ssh/config; Python extension also installed on the Pi's VS Code server.

## Now
- [x] Add the new laptop's SSH key to the Pi
- [x] Check what's on the Pi: venv built, hello.py not yet written
- [x] Confirm which parts arrived (all but 2, not needed yet)

## Brain (behind schedule, was due Dec 17)
- [x] B1 Linux basics, venv, hello.py, first push
- [x] B2 see.py live window (30 fps @1280x720 with MJPG; YUYV caps at 5), motion.py background-subtraction tracker + smoothing
- [ ] B3 YOLO live detection, watch chip temperature  <- NEXT. Motion tracker merges hand+bottle; YOLO class filter fixes it
- [ ] B4 Pick a stand-in target (phone/bottle), get its (x, y)
- [ ] B5 detect.py, commit and push

## Body (Dec 18-31, at home)
- [ ] Y1 Voltage, current, ground; plan wiring
- [ ] Y2 One servo on the PCA9685, servo_test.py
- [ ] Y3 Build pan-tilt, aim(pan, tilt)
- [ ] Y4 Laser via 2N2222 + 1 kOhm, kill switch, glasses on
- [ ] Y5-6 Calibrate, pixel_to_angle, click-to-aim (within ~2 cm)

## Nervous system (January, done Jan 19)
- [ ] Autonomous tracking in turret.py
- [ ] Safety checks pass, known_good.cfg saved

## Portfolio (recruiting depends on this)
- [ ] Photos + short video of each milestone
- [ ] Fill in resume numbers: fps, range, aim error, loop latency

## Pi setup facts (2026-12-20)
- Webcam Brio 100 = /dev/video0 (uvcvideo). Always set FOURCC MJPG before width/height.
- OpenCV 5.1.0 in venv (pip opencv-python). DISPLAY=:0 in ~/.bashrc; monitor 1920x1080, so two windows at 960x540.
- B2 guide: https://claude.ai/artifact/DHxjKM8JeMDYsrVwK8fcYK

## Decisions (2026-12-20)
- Target: a stand-in object for v1. Real mosquitoes would need a much better camera, so the final target may be something bigger.
- Parts: most have arrived; 2 items are still missing, and they aren't needed until later in the Body phase.
- Repo is public (for the portfolio).
- Time budget: ~10 hrs/week through Jan 19.
