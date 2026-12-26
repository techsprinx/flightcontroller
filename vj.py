
import serial
import pyvjoy
import time

esp = serial.Serial("COM6", 115200, timeout=1)
joy = pyvjoy.VJoyDevice(1)

print("Flight controller connected!")

time.sleep(2)
esp.reset_input_buffer()

while True:
    try:
        data = esp.readline().decode().strip()

        if not data:
            continue

        # Parse X and Y
        x, y = map(int, data.split(","))

        # X-axis: 0 - 32767
        x = max(0, min(32767, x))

        # Y-axis: 0 - 100, center = 53
        y = max(0, min(100, y))

        # Map Y to vJoy range
        if y <= 53:
            y = int((y / 53) * 16384)
        else:
            y = int(16384 + ((y - 53) / 47) * 16383)

        # Update vJoy
        x=x-500
        y=y+1400
        if x >= 16400 and x <= 16688:
            x = 16657
        if y >= 15929 and y <= 16238:
            y = 16238
        joy.set_axis(pyvjoy.HID_USAGE_X, x)
        joy.set_axis(pyvjoy.HID_USAGE_Y, y)

        print("X:", x, "| Y:", y)

    except (ValueError, UnicodeDecodeError):
        continue

    except KeyboardInterrupt:
        break

esp.close()
