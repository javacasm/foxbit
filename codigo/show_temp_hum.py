from machine import I2C, Pin
import time
import ahtx0
from display_grok import show_number

i2c = I2C(0, scl=Pin(22), sda=Pin(21)) # Initialize I2C
sensor = ahtx0.AHT20(i2c)

while True:
    brillo = 30
    color_temperature = (brillo,brillo,0)
    color_humidity = (0,brillo,brillo)
    print("Temperature: {:.2f} °C, Humidity: {:.2f} %".format(sensor.temperature, sensor.relative_humidity))
    show_number(int(sensor.temperature),color_temperature)
    time.sleep(0.5)
    show_number(int(sensor.relative_humidity),color_humidity)
    time.sleep(0.5)