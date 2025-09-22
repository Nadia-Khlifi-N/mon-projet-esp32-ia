import paho.mqtt.client as mqtt
import json
import time
import random

# Configuration MQTT

broker = "localhost"
port = 1884  # ← Changé de 1883 à 1884
topic = "esp32/sensors"

# Création du client
client = mqtt.Client()

# Connexion au broker
client.connect(broker, port)

# Simulation de données de capteurs
try:
    while True:
        # Données simulées
        sensor_data = {
            "temperature": round(25 + random.uniform(-2, 2), 2),
            "humidity": round(50 + random.uniform(-10, 10), 2),
            "device_id": "esp32_sim_001",
            "timestamp": time.time()
        }
        
        # Conversion en JSON et envoi
        payload = json.dumps(sensor_data)
        client.publish(topic, payload)
        print(f"Données envoyées: {payload}")
        
        # Attente de 3 secondes
        time.sleep(3)

except KeyboardInterrupt:
    print("Arrêt du programme")
    client.disconnect()