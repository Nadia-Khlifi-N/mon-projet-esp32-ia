import paho.mqtt.client as mqtt
import json
import csv
import time

# Configuration MQTT
broker = "localhost"
port = 1884
topic = "esp32/sensors"

# Fichier CSV pour enregistrement
csv_file = "sensor_data.csv"

# Initialisation du fichier CSV
with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Temperature", "Humidity"])

# Callback pour la réception des messages
def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print(f"Received `{data}` from `{msg.topic}` topic")
        
        # Enregistrement dans le CSV
        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([data['timestamp'], data['temperature'], data['humidity']])
            
    except Exception as e:
        print(f"Error processing message: {e}")

# Callback pour la connexion
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker!")
        client.subscribe(topic)
    else:
        print(f"Failed to connect, return code {rc}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port)
client.loop_forever()