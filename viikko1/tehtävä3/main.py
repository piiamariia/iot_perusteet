import machine
import utime
import urandom

led = machine.Pin(14, machine.Pin.OUT)
button = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_UP)

timer_start = 0

def button_handler(pin): 
    global timer_start
    button.irq(handler=None)
    reaction_time = utime.ticks_diff(utime.ticks_ms(), timer_start)
    print("Your reaction time was " + str(reaction_time) + " ms")
    print("Program complete")


led.value(1)

utime.sleep(urandom.uniform(1,10))

led.value(0)
timer_start = utime.ticks_ms()

button.irq(trigger=machine.Pin.IRQ_RISING, handler=button_handler)

while True:
    utime.sleep(1)