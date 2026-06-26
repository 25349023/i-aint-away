import board
import digitalio
import storage
import usb_cdc
import usb_hid

gp5 = digitalio.DigitalInOut(board.GP5)
gp5.direction = digitalio.Direction.INPUT
gp5.pull = digitalio.Pull.UP

if gp5.value:  # default
    storage.disable_usb_drive()
    usb_cdc.disable()  # disable serial port

usb_hid.enable((usb_hid.Device.MOUSE,))
