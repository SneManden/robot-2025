#!/usr/bin/env -S /bin/sh -c '"$(dirname "$0")/.venv/bin/python" "$0" "$@"'
# ^--- https://stackoverflow.com/a/73696739

from time import sleep, time
import random
import paho.mqtt.client as mqtt
import json
#from mpu6050 import mpu6050

broker = "localhost" #'192.168.1.45'
port = 1883
keep_alive_seconds = 60

topic = "crobot25/test"

def loop(client:mqtt.Client):
    #sensor = mpu6050(0x68)

    i = 0
    while True:
        payload = "foo" #sensor.get_accel_data()

        i += 1
        print(f"{i} Publishing x/y/z values...")
        client.publish(topic, json.dumps(payload))

        sleep(0.5)

def run():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    if client.connect(broker, port, keep_alive_seconds) != 0:
        print("Failed to connect to MQTT broker.")
    else:
        print("Connected!")

    try:
        print("Press CTRL+C to exit...")
        loop(client)
    except KeyboardInterrupt:
        print()
        pass
    except Exception as ex:
        print(f"Caught an Exception, something went wrong... {ex}")
    finally:
        print("Disconnecting from the MQTT broker")
        client.disconnect()   
    
if __name__ == '__main__':
    run()
