import matplotlib.pyplot as plt
import matplotlib.animation as animation
import paho.mqtt.client as mqtt
import json
from collections import deque

class PythonDashboard:
    def __init__(self):
        self.temperatures = deque(maxlen=20)
        self.humidities = deque(maxlen=20)
        
        # Configuration MQTT
        self.client = mqtt.Client()
        self.client.on_message = self.on_message
        self.client.connect("localhost", 1884)
        self.client.subscribe("esp32/sensors")
        self.client.loop_start()
        
        # Configuration du graphique
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(10, 8))
        
    def on_message(self, client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            self.temperatures.append(data['temperature'])
            self.humidities.append(data['humidity'])
        except Exception as e:
            print(f"Erreur: {e}")
    
    def update_plot(self, frame):
        self.ax1.clear()
        self.ax2.clear()
        
        self.ax1.plot(list(self.temperatures), 'r-', marker='o')
        self.ax1.set_title('Température (°C)')
        self.ax1.grid(True)
        
        self.ax2.plot(list(self.humidities), 'b-', marker='o')
        self.ax2.set_title('Humidité (%)')
        self.ax2.grid(True)
        
        plt.tight_layout()
    
    def start(self):
        ani = animation.FuncAnimation(self.fig, self.update_plot, interval=1000)
        plt.show()

# Lancement du dashboard
if __name__ == "__main__":
    dashboard = PythonDashboard()
    dashboard.start()