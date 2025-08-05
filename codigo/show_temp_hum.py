# Show humidity and Temperatura on display
# v2 by javacasm & grok

from machine import I2C, Pin, TouchPad
import time
import ahtx0
from display_grok import show_number, clear_display

button_a = Pin(0, Pin.IN, Pin.PULL_UP) # Button A
button_b = Pin(4, Pin.IN, Pin.PULL_UP) # Button B

touch = TouchPad(Pin(27)) # Initialize touch pin

i2c = I2C(0, scl=Pin(22), sda=Pin(21)) # Initialize I2C
sensor = ahtx0.AHT20(i2c)

brillo = 3
color_temperature = (brillo,0,0)
color_humidity = (0,brillo,0)

showing = False

def show_data(show_temp = True ,show_hum = True):
    print("Temperature: {:.2f} °C, Humidity: {:.2f} %".format(sensor.temperature, sensor.relative_humidity))
    if    show_temp:
        show_number(int(sensor.temperature),color_temperature)
    if show_temp and show_hum:
        time.sleep(0.5)
    if show_hum:
        show_number(int(sensor.relative_humidity),color_humidity)

while True:
    if not button_a.value(): # Button A pressed
        show_data(show_temp = True, show_hum = False)
        time.sleep(0.5)
        clear_display()
    if not button_b.value(): # Button B pressed
        show_data(show_temp = False, show_hum = True)
        time.sleep(0.5)
        clear_display()
    touch_value = touch.read() # Read touch value
    if touch_value < 500: # Determine touch based on threshold
        showing = not showing
        print(f'Showing {showing}')
        time.sleep(0.5) # debouncing
    if showing:
        show_data(show_temp = True, show_hum = True)
        time.sleep(0.5)
    else:
        clear_display()
        