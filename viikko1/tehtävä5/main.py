import machine
import utime
import dht

sensor = dht.DHT22(machine.Pin(15))

print("Weather station ready...")

while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        print("Temperature: {:.1f} °C   Humidity: {:.1f} %".format(temp, hum))
    except OSError as e:
        print("Sensor read error:", e)
    
    utime.sleep(2)