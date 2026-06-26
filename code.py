import random 
import time

import adafruit_hid.mouse
import usb_hid

mouse = adafruit_hid.mouse.Mouse(usb_hid.devices)
print("I am not away!")

while True:
    for mv in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
        for i in range(25):
            mouse.move(*mv)
            time.sleep(0.05)
    
    time.sleep(random.randrange(2, 6))
