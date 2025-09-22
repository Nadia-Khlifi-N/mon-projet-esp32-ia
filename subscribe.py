import paho.mqtt.client as mqtt
import json

# Configuration MQTT
broker = "localhost"
port = 1884  # ← Changé de 1883 à 1884
topic = "esp32/sensors"

# Callback pour la réception des messages
def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print(f"📡 Reçu: Température={data['temperature']}°C, Humidité={data['humidity']}%")
    except Exception as e:
        print(f"❌ Erreur de décodage: {e}")

# Configuration du client
client = mqtt.Client()
client.on_message = on_message

# Connexion et abonnement
client.connect(broker, port)
client.subscribe(topic)

print("🎯 En attente de données sur le topic 'esp32/sensors'...")
print("📋 Appuyez sur Ctrl+C pour arrêter.")

try:
    client.loop_forever()
except KeyboardInterrupt:
    print("Arrêt de l'abonnement")
    client.disconnect()