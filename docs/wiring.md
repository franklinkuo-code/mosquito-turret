# Wiring plan (Y1, 2026-12-26)

Planned, not built. "Typical" values are not measurements; replace them with dated readings.

```
WALL 5 V 3 A --> KILL SWITCH --> SCREW ADAPTER (+) --> PCA9685 V+  --> servos (red)
                                               (-) --> PCA9685 GND --> servos (brown)
                                                            |
Pi 5 (own USB-C supply) ------- pin 6 GND ------------------+   shared ground
```

## Connections
| # | From | To | Why |
|---|---|---|---|
| 1 | 5 V supply, kill switch, adapter + | PCA9685 green terminal V+ | Servo power |
| 2 | Adapter - | PCA9685 green terminal GND | Return path |
| 3 | Pi pin 1 (3.3 V) | PCA9685 VCC | Powers the chip only |
| 4 | Pi pin 3 (SDA) | PCA9685 SDA | I2C data |
| 5 | Pi pin 5 (SCL) | PCA9685 SCL | I2C clock |
| 6 | Pi pin 6 (GND) | PCA9685 GND | Shared 0 V reference |
| 7 | Pan servo | Channel 0 | Brown GND, red V+, orange signal |
| 8 | Tilt servo | Channel 1 | Same |

**V+ and VCC are different pins.** VCC gets 3.3 V from the Pi. 5 V on VCC would pull SDA/SCL to 5 V and can damage the Pi. Leave the V+ pin on the 6-pin side header empty.

## Laser (Y4, only if the label says Class 2, <1 mW)
| From | To |
|---|---|
| Pi pin 11 (GPIO 17) | 1 kOhm resistor, then 2N2222 base |
| 2N2222 base | 10 kOhm resistor to GND (keeps the laser off if the Pi wire is loose) |
| 2N2222 emitter | GND (Pi pin 9) |
| 2N2222 collector | Laser minus |
| Laser plus | Switched 5 V: V+ pin of an unused PCA9685 channel, only if the module is rated 5 V |

- Feeding the laser from switched 5 V makes the kill switch cut the servos and the laser. The CAD build steps left this supply pin open and assumed the switch cut the servos only.
- Base current: (3.3 - 0.7) V / 1 kOhm = 2.6 mA.
- 2N2222 pin order varies by maker. Check the datasheet for the marking on the part.

## Multimeter checks (nothing connected to the Pi or PCA9685)
Black probe in COM, red in V/Ohm, never the A socket.

| Check | Expect | Measured | Date |
|---|---|---|---|
| Continuity, probes touching | beep | beep | 2026-12-26 |
| 1 kOhm resistor | about 950 to 1050 Ohm (5% part) | 1005 Ohm | 2026-12-26 |
| Kill switch ON, supply plugged in, adapter + to - (DC volts) | about +5 V; a minus sign means the leads or polarity are reversed | 5.4 V | 2026-12-27 |
| Kill switch OFF, same probes | falls to about 0 V | 0 V | 2026-12-27 |

The 5.4 V reading is with no load. Measure again with a servo moving (Y2). Before Y4, check the laser's rated maximum voltage against the measured supply, not the 5 V on the label.

## Order of work
1. Unplug everything before moving a wire.
2. Check polarity with the meter before connecting the PCA9685.
3. Connect ground first, power last.
