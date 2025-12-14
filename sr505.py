from gpiozero import MotionSensor
import time
pir = MotionSensor(17)

while True:
    pir.wait_for_motion()
    print("Motion Detected")
    time.sleep(2)
    pir.wait_for_no_motion()
    print("No Motion Detected")
    time.sleep(2)