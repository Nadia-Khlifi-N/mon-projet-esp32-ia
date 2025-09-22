<<<<<<< HEAD
# IoT Sensor Simulation with MQTT

This project simulates an ESP32 device sending temperature and humidity data via MQTT.

## Requirements

- Python 3
- Mosquitto MQTT broker
- paho-mqtt library

## Installation

1. Install Mosquitto broker.
2. Install required Python libraries:
pip install paho-mqtt

## Usage

1. Start the Mosquitto broker on port 1884.
2. Run the subscriber to listen for data:

python data_subscriber.py

3. Run the ESP32 simulator to publish data:

python esp32_simulator.py


## Files

- `esp32_simulator.py`: Simulates an ESP32 device publishing sensor data.
- `data_subscriber.py`: Subscribes to the MQTT topic and logs data to a CSV file.
=======
# mon-projet-esp32-ia
Simuler le comportement d’un ESP32 équipé d’un capteur DHT22 (température + humidité) en Python, publier les données via le protocole MQTT (broker Mosquitto), puis les visualiser en temps réel sur un dashboard élégant avec Node-RED.
>>>>>>> b2d876ffe9e0a3ec50c5e3d67fbfe0fed70258a6
