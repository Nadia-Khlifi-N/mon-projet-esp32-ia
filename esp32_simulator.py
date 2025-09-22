import paho.mqtt.client as mqtt
import json
import time
import random

# Configuration MQTT
broker = "localhost"
port = 1884
topic = "esp32/sensors"

# Paramètres de simulation
temperature = 25.0  # Valeur initiale
humidity = 50.0     # Valeur initiale

# Création du client
client = mqtt.Client()

# Callback pour la connexion
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker!")
    else:
        print(f"Failed to connect, return code {rc}")

client.on_connect = on_connect

# Connexion au broker
client.connect(broker, port)

# Simulation de données de capteurs
try:
    while True:
        # Simulation de variations aléatoires mais réalistes
        temperature += random.uniform(-0.5, 0.5)
        humidity += random.uniform(-1, 1)
        
        # Assurer que les valeurs restent dans des plages raisonnables
        temperature = max(20, min(30, temperature))
        humidity = max(30, min(80, humidity))
        
        # Création du message JSON
        message = {
            "temperature": round(temperature, 2),
            "humidity": round(humidity, 2),
            "timestamp": time.time()
        }
        
        # Publication
        result = client.publish(topic, json.dumps(message))
        status = result.rc
        if status == mqtt.MQTT_ERR_SUCCESS:
            print(f"Send `{message}` to topic `{topic}`")
        else:
            print(f"Failed to send message to topic {topic}")
        
        time.sleep(2)  # Envoi toutes les 2 secondes

except KeyboardInterrupt:
    print("Simulation stopped.")
    client.disconnect()