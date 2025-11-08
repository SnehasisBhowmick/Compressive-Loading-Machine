import serial
import time

SERIAL_PORT = 'COM7'
BAUD_RATE = 9600

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)

print("Listening on", SERIAL_PORT)

try:
    while True:
        count = 0
        start_time = time.time()
        while time.time() - start_time < 1:
            if ser.in_waiting:
                data = ser.readline()
                count += 1
        print(f"Received {count} data items in the last second")
except KeyboardInterrupt:
    print("Stopped.")
finally:
    ser.close()