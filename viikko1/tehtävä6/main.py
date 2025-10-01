import network
import urequests
import machine
import utime
import dht


WIFI_SSID = "oma-wifi-nimi"
WIFI_PASS = "oma-wifi-salasana"
THINGSPEAK_API_KEY = "OMA_API_KEY"
DHT_PIN = 15

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(WIFI_SSID, WIFI_PASS)
    print("Connecting to WiFi", end="")
    while not wlan.isconnected():
        print(".", end="")
        utime.sleep(1)
    print("\nConnected to WiFi:", wlan.ifconfig())

sensor = dht.DHT22(machine.Pin(DHT_PIN))

def send_to_thingspeak(temp, hum):
    try:
        url = "https://api.thingspeak.com/update?api_key={}&field1={}&field2={}".format(
            THINGSPEAK_API_KEY, temp, hum
        )
        response = urequests.get(url)
        print("ThingSpeak response:", response.text)
        response.close()
    except Exception as e:
        print("Error sending to ThingSpeak:", e)

connect_wifi()
print("Weather station started...")

while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        print("Temp: {:.1f} °C  Hum: {:.1f} %".format(temp, hum))
        
        send_to_thingspeak(temp, hum)
    except OSError as e:
        print("Sensor read error:", e)
    
    utime.sleep(15)