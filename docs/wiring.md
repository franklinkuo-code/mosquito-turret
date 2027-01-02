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
| 1 | 5 V supply, kill switch, adapter + | PCA9685 side header **V+** pin (purple wire, since 2026-12-30) | Servo power. Workaround, see below |
| 2 | Adapter - | PCA9685 green terminal GND | Return path |
| 3 | Pi pin 1 (3.3 V) | PCA9685 VCC | Powers the chip only |
| 4 | Pi pin 3 (SDA) | PCA9685 SDA | I2C data |
| 5 | Pi pin 5 (SCL) | PCA9685 SCL | I2C clock |
| 6 | Pi pin 6 (GND) | PCA9685 GND | Shared 0 V reference |
| 7 | Pan servo | Channel 0 | Brown GND, red V+, orange signal |
| 8 | Tilt servo | Channel 1 | Same |

**V+ and VCC are different pins.** VCC gets 3.3 V from the Pi. 5 V on VCC would pull SDA/SCL to 5 V and can damage the Pi. The side header V+ pin sits right next to VCC, so check the purple wire before every power-on.

## V+ workaround (2026-12-30)
On both boards from the 2-pack, 5 V at the green terminal does not reach the servo pins. Multimeter readings:

| Where | Reading |
|---|---|
| Green terminal screws, both boards | 5.4 V |
| Terminal solder joints, board 2 | 5.4 V |
| Side V+ pin, fed from the green terminal | about 0 V (board 1), about 0.7 V (board 2) |
| Red servo pin, fed from the side V+ pin, no servo (board 2) | 5.4 V |

- Polarity was checked with a continuity test on board 1: the black wire screw is GND. Cause on the boards not confirmed.
- Fix in use on board 2: purple wire from adapter + to the side V+ pin. **Purple = 5 V.** Black stays on the green terminal GND.
- This skips any reverse-polarity protection at the terminal. Check polarity with the meter after any rewiring.
- Replace the boards before the final build.

## Laser (Y4, only if the label says Class 2, <1 mW)
| From | To |
|---|---|
| Pi pin 11 (GPIO 17) | 1 kOhm resistor, then 2N2222 base |
| 2N2222 base | 10 kOhm resistor to GND (keeps the laser off if the Pi wire is loose) |
| 2N2222 emitter | GND (Pi pin 9) |
| 2N2222 collector | Laser minus |
| Laser plus | 1N4007 diode (stripe toward the laser), fed from switched 5 V: the red V+ pin of PCA9685 channel 15 |

- Feeding the laser from switched 5 V makes the kill switch cut the servos and the laser. The CAD build steps left this supply pin open and assumed the switch cut the servos only.
- The diode is there because the supply measured 5.4 V and Quarton datasheets for this laser disagree on the maximum (5 V or 6 V). Expect about 4.6 V at the laser; measure it with the LED stand-in first. The laser label wins.
- Laser: Quarton VLM-650-03 LPT from the shopping list (confirmed 2027-01-01). Its listing says Class 2, <1 mW; the printed label still needs reading.
- The laser body is connected to its plus side: keep it off grounded metal.
- Wire colors as built (2027-01-02): white = GPIO 17 signal (the guide calls it orange), black = ground to pin 9, blue = row 5 to the - rail, dark purple = row 20 to channel 15 red. The light purple wire is the separate 5 V feed from adapter + to the side V+ pin.
- Base current: (3.3 - 0.7) V / 1 kOhm = 2.6 mA.
- 2N2222 pin order varies by maker. Check the datasheet for the marking on the part.
- The 2N2222 is in the electronics fun kit (ELEGOO E3 on the shopping list), marked PN2222. Found 2027-01-01.

### Resistor colors
| Resistor | Seen on the part (2027-01-01) | Standard 5-band code | Same code read from the other end |
|---|---|---|---|
| 1 kOhm | maroon, brown, black, brown | brown, black, black, brown + brown | brown, brown, black, black, brown |
| 10 kOhm | brown, orange, black, brown | brown, black, black, red + brown | brown, red, black, black, brown |

- The colors seen fit the code read from the other end, with the two black bands counted as one and red looking orange. Not confirmed.
- Check with the multimeter before wiring: about 1 kOhm and 10 kOhm. If the orange band is really orange, that part is 100 kOhm.

## Multimeter checks (nothing connected to the Pi or PCA9685)
Black probe in COM, red in V/Ohm, never the A socket.

| Check | Expect | Measured | Date |
|---|---|---|---|
| Continuity, probes touching | beep | beep | 2026-12-26 |
| 1 kOhm resistor | about 950 to 1050 Ohm (5% part) | 1005 Ohm | 2026-12-26 |
| Kill switch ON, supply plugged in, adapter + to - (DC volts) | about +5 V; a minus sign means the leads or polarity are reversed | 5.4 V | 2026-12-27 |
| Kill switch OFF, same probes | falls to about 0 V | 0 V | 2026-12-27 |

With one servo sweeping (no arm), the lowest reading at the red channel 15 pin was about 5.4 V (2026-12-30). Measure again with both servos. Before Y4, check the laser's rated maximum voltage against the measured supply, not the 5 V on the label.

## Order of work
1. Unplug everything before moving a wire.
2. Check polarity with the meter before connecting the PCA9685.
3. Connect ground first, power last.
