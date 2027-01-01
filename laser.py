# Y4: switch the laser (or its LED stand-in) from GPIO 17, physical pin 11.
# Run it with no arguments for the test menu. "python laser.py off" just forces the pin low.
# The laser is off at startup and goes off on quit, error, Ctrl+C or a closed SSH window.
# A hard kill (kill -9) can't be caught in code. Test that with the LED first.
import glob
import signal
import sys
import time

PIN = 17          # GPIO number, not the physical pin number
PULSE_S = 2       # short flash for normal tests
HOLD_S = 20       # long enough to read a multimeter, then it turns itself off


def find_chip():
    """Return the path of the chip that drives the Pi 5's 40-pin header."""
    import gpiod

    for path in sorted(glob.glob("/dev/gpiochip*")):
        with gpiod.Chip(path) as chip:
            if chip.get_info().label == "pinctrl-rp1":
                return path
    raise RuntimeError("Pi 5 header GPIO chip not found")


class Laser:
    """Use as `with Laser() as laser:` so the laser always ends up off."""

    def __enter__(self):
        import gpiod
        from gpiod.line import Direction, Value

        self._value = Value
        settings = gpiod.LineSettings(
            direction=Direction.OUTPUT, output_value=Value.INACTIVE
        )
        self._line = gpiod.request_lines(
            find_chip(), consumer="laser", config={PIN: settings}
        )
        return self

    def on(self):
        self._line.set_value(PIN, self._value.ACTIVE)

    def off(self):
        self._line.set_value(PIN, self._value.INACTIVE)

    def flash(self, seconds):
        """Turn on for a fixed time. It goes off even if the wait is interrupted."""
        try:
            self.on()
            time.sleep(seconds)
        finally:
            self.off()

    def __exit__(self, *exc):
        try:
            self.off()
        finally:
            self._line.release()


def stop(signum, frame):
    """Turn a kill request or a closed SSH window into a normal exit."""
    sys.exit(f"stopped by signal {signum}")


def menu(laser):
    print("Laser is OFF. Enter = 2 s flash, h = hold for 20 s, q = quit")
    while True:
        choice = input("> ").strip().lower()
        if choice == "q":
            return
        if choice not in ("", "h"):
            print("Enter, h or q")
            continue
        seconds = HOLD_S if choice == "h" else PULSE_S
        print(f"ON for {seconds} s (Ctrl+C stops it)", flush=True)
        laser.flash(seconds)
        print("OFF")


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGHUP, stop)
    try:
        with Laser() as laser:
            if sys.argv[1:] != ["off"]:
                menu(laser)
    except (KeyboardInterrupt, EOFError):
        print("\nstopped")
    print("laser off")
