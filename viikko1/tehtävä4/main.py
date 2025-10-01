import machine
import utime

PIR_PIN   = 15
LED_PIN   = 14
BUZZER_PIN= 12
COOLDOWN_MS = 10000

pir = machine.Pin(PIR_PIN, machine.Pin.IN)
led = machine.Pin(LED_PIN, machine.Pin.OUT)
buzzer = machine.Pin(BUZZER_PIN, machine.Pin.OUT)

last_alert = 0

def alert_action():
    print("Motion detected")
    for _ in range(3):
        buzzer.value(1)
        utime.sleep(0.18)
        buzzer.value(0)
        utime.sleep(0.12)
    for _ in range(3):
        led.value(1)
        utime.sleep(0.25)
        led.value(0)
        utime.sleep(0.15)

def pir_handler(pin):
    global last_alert
    pir.irq(handler=None)
    now = utime.ticks_ms()
    if utime.ticks_diff(now, last_alert) >= COOLDOWN_MS:
        last_alert = now
        alert_action()
    else:
        utime.sleep_ms(200)
        pir.irq(trigger=machine.Pin.IRQ_RISING, handler=pir_handler)

pir.irq(trigger=machine.Pin.IRQ_RISING, handler=pir_handler)

print("Burglary alarm ready. Waiting for motion...")

while True:
    utime.sleep(1)