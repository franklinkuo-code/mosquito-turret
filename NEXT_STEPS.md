# Next steps (updated 2027-01-02)

Status 2026-12-30: Brain (B1-B5) , Y1 and Y2 done. detect.py runs on the Pi at 10 fps and stays cool. Next: Y3. motion.py's smoothing fix is on the Pi; its live check isn't confirmed.
On the Pi, a hello.py edit and .vscode/settings.json were left uncommitted on purpose (as of Dec 20).
Laptop: VS Code + Remote-SSH + Python extension installed; `ssh frank` alias in ~/.ssh/config; Python extension also installed on the Pi's VS Code server.

## Now
- [ ] Start: VS Code > Remote-SSH > frank > ~/mosquito_project. Then `git pull`, `source venv/bin/activate`, `webcam-off`, `python yolo_live.py`
- [x] Screen side of the phone at 2 m: works well (2026-12-23, by eye, NCNN)
- [x] Heat: fixed by fitting the cooler's thermal pads (numbers under B3). Rerun any time with `bash ~/heat_test/run.sh` on the Pi
- [x] Tried `imgsz=320`, went back to the default (numbers under B3)
- [x] NCNN installed, detect.py uses it with a 10 fps cap. Model folder is git-ignored; export command is in detect.py
- [x] Finish Y1: four multimeter checks done, readings in docs/wiring.md
- [x] Y2: wire the PCA9685 and one servo, write servo_test.py, measure the supply again while the servo moves (5.4 V with no load)
  - 2026-12-27: Pi wired to the PCA9685, I2C turned on, `i2cdetect -y 1` shows 0x40 and 0x70. Next: 5 V to the green terminal (guide Step 3)
  - 2026-12-29: board was missing from the scan, back after a restart (cause not confirmed; check the SDA/SCL wires if it drops again). SSH also reset every connection until that restart, cause unknown
  - 2026-12-29: ServoKit installed on the Pi, servo_test.py written and opens the board. Not run with a servo yet. After ServoKit runs, the scan shows only 0x40 until the board loses power; that is normal
  - 2026-12-30: guide Steps 3-4 done. Green terminal reads 5.4 V with no servo (multimeter, entered in the guide). One servo plugged into channel 0. Next: run servo_test.py (Step 5)
  - 2026-12-30: first servo runs did nothing because 5 V stopped between the green terminal and the servo pins on both boards. Now on board 2 with a purple 5 V wire to the side V+ pin (readings in docs/wiring.md)
  - 2026-12-30: FIRST SERVO MOVEMENT. Second servo on board 2 jumped when the kill switch went on, with all channels holding 120 degrees (1747 us). VCC, OE and the PWM outputs checked OK by multimeter. Full sweep then seen turning. Still to do: retest the first servo
  - 2026-12-30: Step 6 passed. Red servo pin on channel 15, one servo, no arm: 5.4 V still, lowest about 5.4 V during a 20 degree sweep (multimeter). An earlier run read 4.02 V; judged a misreading because the probe probably touched the black channel 15 pin. Measure again with both servos in Y3
  - [ ] Get a refund or replacement for the PCA9685 2-pack
- [ ] Before the laser is connected: LED failure tests pass (kill -9 is the one most likely to fail) and the voltage at the laser is 2.6 to 5 V
- [ ] While building, record: detect.py finding the phone, caliper readings vs the CAD, and photos of the four multimeter checks
- [ ] Optional: raise the 10 fps cap in detect.py (heat headroom is there now), then rerun the heat test
- [x] Sync the Pi with GitHub, install ultralytics 8.4.254
- [ ] Run motion.py on the Pi and check the blue circle settles on the red dot
- [x] Add the new laptop's SSH key to the Pi
- [x] Check what's on the Pi: venv built, hello.py not yet written
- [x] Confirm which parts arrived (all but 2, not needed yet)

## CAD (2026-12-22, designed, not built)
3D model: https://claude.ai/artifact/JctZCJVxPT7AgzdZDDhaf1 (STEP and drill template in cad/; build steps only on the laptop that made them, in private/build-steps.json)
- [ ] **Read the laser's label. Don't power it unless it says Class 2, <1 mW.** Otherwise swap it for the LPT version (same size)
- [ ] Before drilling, measure and compare with the CAD: bracket holes and size, servo tabs, PCA9685 holes, laser diameter (7 mm)
- [ ] Print cad/drill-template.pdf at 100% and check the scale bar with a ruler
- [ ] Have someone experienced look over the design before using it

## Schedule (re-planned Dec 22, about 10 hrs/week)
| Phase | Dates |
|---|---|
| Brain B3-B5 | Dec 22 - Dec 29 |
| Body Y1-Y6 | Dec 30 - Jan 9 |
| Nervous system | Jan 10 - Jan 17 |
| Buffer, video, final numbers | Jan 18 - Jan 19 |

If Body slips past Jan 9, cut the Kalman filter first. Never cut the safety checks.

## Brain (Dec 22-29)
- [x] B1 Linux basics, venv, hello.py, first push
- [x] B2 see.py live window (30 fps @1280x720 with MJPG; YUYV caps at 5), motion.py background-subtraction tracker + smoothing
- [x] B3 YOLO live detection, watch chip temperature. Motion tracker merges hand+bottle; YOLO class filter fixes it
  - Measured night of 2026-12-22/23: yolo_live.py, yolo26n.pt (PyTorch, default image size), 1280x720 camera: 5 fps (on-screen counter), 79.6 C chip (vcgencmd measure_temp, run length not recorded). get_throttled=0x0 afterwards, so no throttling. Fan works.
  - Water bottle gets labelled "cell phone" at about 0.67 confidence (read off screen), so raising conf won't fix it. Leaning toward the real phone as the target
  - Phone test 2026-12-23 (by eye, yolo_live.py, conf=0.4): box works pretty well overall. Back (camera side) of the iPhone is not detected past 1 m. Fingers over the phone shrink the box to the uncovered part, which shifts its center
  - Decision: target is the phone, screen side facing the camera, held by the edges
  - detect.py run 2026-12-23 evening: peak 80.1 C (read by eye from watch, run length not recorded). get_throttled read 0x0 when first checked, then 0x80000 at 18:47: the soft temperature limit was reached at some point since boot; no undervoltage or hard throttling flags
  - Empty hand gives None. Back of the phone still drops to None sometimes at 1-2 m, better than the earlier test
  - imgsz=320 test 2026-12-23 (logged every 2 s, stopped early at 277 s): 13.4 fps after the first minute, peak 82.3 C at 205 s. Detection looked much worse by eye. Not a fix for heat: the loop has no speed limit, so the chip stays busy
  - NCNN 2026-12-23 (15 s benchmark each, 1280x720 frames, 384x640 model input): 41.1 ms/frame (24.3 fps) vs PyTorch 210 ms (4.8 fps). Same objects on the test image. Uncapped it still reached 79.6 C
  - detect.py with NCNN + 10 fps cap, 60 s run, cooler (Armor Lite V5) with outer case off: 9.98 fps, peak in sampled log rows 74.1 C, get_throttled 0x0. Still climbing slowly, so not a steady-state number
  - 2 m test 2026-12-23 (by eye, detect.py with NCNN): screen side works well, back doesn't. Likely cause: reflections off the silver case (not tested)
  - 10-minute run 2026-12-23 (599 s, logged every 2 s, NCNN, 10 fps cap, fullscreen window, outer case off, started warm): 9.9 fps, peak 81.2 C, mean 79.3 C after 5 min. Soft temperature limit reached (0x80000), no hard throttling or undervoltage flags. Fan 7475 rpm at the end
  - Cause of the heat: the cooler had no thermal pads. Pad sizes per 52Pi's diagram: 17x17x1.5 mm on the main chip, 12x15x3 mm on the memory
  - 10-minute run 2026-12-23 with pads (600 s, logged every 2 s, same detect.py settings, cooler start): 9.8 fps, peak 52.1 C, mean 49.6 C after 5 min, get_throttled 0x0, fan about 2350 rpm. Without pads: peak 81.2 C, mean 79.3 C
  - Keep the fan cord tied clear of the blades (it was hitting them)
- [x] B4 Pick a stand-in target (phone), get its (x, y)
- [x] B5 detect.py, commit and push

## Body (Dec 30 - Jan 9)
- [x] Y1 Voltage, current, ground; plan wiring (docs/wiring.md, checks passed 2026-12-27)
- [x] Y2 One servo on the PCA9685, servo_test.py (moved 2026-12-30)
- [ ] Y3 Build pan-tilt from the CAD, aim(pan, tilt)  <- NEXT: Step 1 (measure parts) in https://claude.ai/artifact/2evqbk23paWpbDo5YVPAHn
- [ ] Y4 Laser via 2N2222 + 1 kOhm, kill switch, glasses on. Guide: https://claude.ai/artifact/4sxpMHaLXewAse2zV5Xzwh (Steps 1-4 use an LED and can be done before Y3 is finished). laser.py written 2027-01-01, tested only against a fake GPIO, not on the Pi
  - 2027-01-02: LED version built and wired to the Pi and PCA9685. Franklin reports all five Step 3 meter checks pass, plus beeps from the - rail to the Pi USB shell and from row 20 to adapter + (kill switch on). No exact readings recorded
  - NEXT: guide Step 4. Kill switch off, boot the Pi, kill switch on (LED must stay dark), `git pull` on the Pi, run laser.py, measure row 15 to row 7 during an `h` hold, then the seven failure tests. Step 4 had not been reported as started
  - Not confirmed: LED long leg in row 10 (if it never lights, turn it around first). The blue jumper from 5a to the - rail slipped out once; tug-test it or replace it
  - Servo is unplugged and stays off until Step 7. Only one servo has been installed so far; tilt comes in Y3
- [ ] Y5-6 Calibrate, pixel_to_angle, click-to-aim (within ~2 cm)

## Nervous system (Jan 10-17, all done Jan 19)
- [ ] Autonomous tracking in turret.py
- [ ] Safety checks pass, known_good.cfg saved

## Portfolio (recruiting depends on this)
- [ ] Photos + short video of each milestone (add the first one to README.md: motion.py tracking the bottle)
  - 2026-12-30: first servo test (silent clip, photos) is on the portfolio site and in README; originals in engineering-recruiting/notes/media/
- [ ] Fill in resume numbers: fps, range, aim error, loop latency

## Pi setup facts (2026-12-20)
- Webcam Brio 100 = /dev/video0 (uvcvideo). Always set FOURCC MJPG before width/height.
- OpenCV 5.1.0 in venv (pip opencv-python). DISPLAY=:0 in ~/.bashrc; monitor 1920x1080, so two windows at 960x540.
- B2 guide: https://claude.ai/artifact/DHxjKM8JeMDYsrVwK8fcYK
- Y1 and Y2 guide (illustrated, Y2 is six steps shown one at a time): https://claude.ai/artifact/XBCc2BscobPBNVnWV1MBNj

## Decisions (2026-12-20)
- Target: a stand-in object for v1. Real mosquitoes would need a much better camera, so the final target may be something bigger.
- Parts: most have arrived; 2 items are still missing, and they aren't needed until later in the Body phase.
- Repo is public (for the portfolio).
- Time budget: ~10 hrs/week through Jan 19.
