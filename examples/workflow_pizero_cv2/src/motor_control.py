#!/usr/bin/env python3

import RPi.GPIO as GPIO
import time

motorA = {
    "pwm": 33, # GPIO13
    "in1": 31, # GPIO06
    "in2": 29  # GPIO05
}

GPIO.setmode(GPIO.BOARD)

GPIO.setup(motorA["pwm"], GPIO.OUT)
GPIO.setup(motorA["in1"], GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(motorA["in2"], GPIO.OUT, initial=GPIO.LOW)
MOTOR = GPIO.PWM(motorA["pwm"], 1000)

print("Start motor forward")
GPIO.output(motorA["in1"], GPIO.HIGH)
GPIO.output(motorA["in2"], GPIO.LOW)
MOTOR.start(100)
time.sleep(10)

# for speed in range(0, 100, 10):
#     print(f"Set speed {speed}%")
#     MOTOR.ChangeDutyCycle(speed)
#     time.sleep(0.1)

# time.sleep(10)
# MOTOR.ChangeDutyCycle(25)
# time.sleep(2)
# MOTOR.ChangeDutyCycle(100)
# time.sleep(2)

# MOTOR.ChangeDutyCycle(0)
# GPIO.output(motorA["in1"], GPIO.LOW)
# GPIO.output(motorA["in2"], GPIO.HIGH)
# MOTOR.ChangeDutyCycle(100)
# time.sleep(2)

# for speed in range(0, 100, 10):
#     print(f"Set speed {speed}%")
#     MOTOR.ChangeDutyCycle(speed)
#     time.sleep(1)
# for speed in range(100, 0, -10):
#     print(f"Set speed {speed}%")
#     MOTOR.ChangeDutyCycle(speed)
#     time.sleep(0.5)

# print(f"Stop")
# MOTOR.stop()
# print("Start motor backward")
# GPIO.output(motorA["in1"], GPIO.LOW)
# GPIO.output(motorA["in2"], GPIO.HIGH)
# MOTOR.start(0)

# for speed in range(0, 100, 10):
#     print(f"Set speed {speed}%")
#     MOTOR.ChangeDutyCycle(speed)
#     time.sleep(1)
# for speed in range(100, 0, -10):
#     print(f"Set speed {speed}%")
#     MOTOR.ChangeDutyCycle(speed)
#     time.sleep(0.5)

print(f"Stop")
MOTOR.stop()
GPIO.cleanup()

print("end!")
