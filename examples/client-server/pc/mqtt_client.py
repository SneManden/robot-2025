#!/usr/bin/env python3

import paho.mqtt.client as mqtt

broker = 'localhost'
port = 1883
keep_alive_seconds = 60

topic = "crobot25/test"

def on_connect(client:mqtt.Client, userdata, flags, rc, properties):
    if rc == 0:
        print("Connected to broker succcesfully.")
        client.subscribe(topic)
    else:
        print(f"Failed to connect, return code {rc}. Please check connection parameters and network.")

def on_message(client:mqtt.Client, userdata, msg:mqtt.MQTTMessage):
    message = msg.payload.decode()
    print(f'Message received: {message}')
    
def run():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(broker, port, keep_alive_seconds)
    client.on_connect = on_connect
    client.on_message = on_message
    
    try:
        print("Press CTRL+C to exit...")
        client.loop_forever()
    except KeyboardInterrupt:
        print()
        pass
    except Exception as ex:
        print(f"Caught an Exception, something went wrong... {ex}")
    finally:
        print("Disconnecting from the MQTT broker")
        client.loop_stop()
        client.disconnect()

if __name__ == '__main__':
    run()
