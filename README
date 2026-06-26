# I Ain't Away

A simple mouse jiggler for the Raspberry Pi Pico using CircuitPython to prevent your computer from going to sleep or showing you as "away".

## Features
- **Automatic Movement**: Simulates small mouse movements in a square pattern.
- **Stealth Mode**: Disables the USB drive and serial port by default (via `boot.py`) to make the device less visible, controlled by a hardware toggle on GP5 (pulled up by default).

## Setup
1. Install [CircuitPython](https://circuitpython.org/board/raspberry_pi_pico/) on your Raspberry Pi Pico.
2. Copy `code.py` and `boot.py` to the root of the Pico.
3. Ensure the `adafruit_hid` library is installed in the `lib/` folder.

## How it Works
- `code.py`: Moves the mouse 25 pixels in four directions every 2-6 seconds.
- `boot.py`: Checks GP5; if high, it disables the USB mass storage and CDC (serial) interfaces, leaving only the HID mouse active.
