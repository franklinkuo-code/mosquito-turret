# Next steps (updated 2026-12-20)

Status: repo has only README + .gitignore. Pi checked 2026-12-20: SSH key works, ~/mosquito_project has README + venv only (no hello.py yet).

## Now
- [x] Add the new laptop's SSH key to the Pi
- [x] Check what's on the Pi: venv built, hello.py not yet written
- [x] Confirm which parts arrived (all but 2, not needed yet)

## Brain (behind schedule, was due Dec 17)
- [ ] B1 Linux basics, venv, hello.py, first push
- [ ] B2 see.py live window, motion.py tracker
- [ ] B3 YOLO live detection, watch chip temperature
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

## Decisions (2026-12-20)
- Target: a stand-in object for v1. Real mosquitoes would need a much better camera, so the final target may be something bigger.
- Parts: most have arrived; 2 items are still missing, and they aren't needed until later in the Body phase.
- Repo is public (for the portfolio).
- Time budget: ~10 hrs/week through Jan 19.
