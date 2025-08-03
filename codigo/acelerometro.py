from machine import I2C, Pin
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21)) # Initialize I2C
print(i2c.scan())
# QMI8658C I2C address
QMI8658C_ADDR = 0x6B

# Initialize the sensor
i2c.writeto_mem(QMI8658C_ADDR, 0x02, b'\x01') # Set operational mode

Qmi8658Register_Ax_L = 53
Qmi8658Register_Gx_L = 59

while True:
    # Read acceleration data
    accel_data = i2c.readfrom_mem(QMI8658C_ADDR, Qmi8658Register_Ax_L , 6)
    # cambio por micropython https://docs.micropython.org/en/latest/library/builtins.html#int.from_bytes
    ax = int.from_bytes(accel_data[0:2], 'little')
    ay = int.from_bytes(accel_data[2:4], 'little')
    az = int.from_bytes(accel_data[4:6], 'little')
    print("Acceleration X: {}, Y: {}, Z: {}".format(ax, ay, az))
    # Read giroscope data
    gyro_data = i2c.readfrom_mem(QMI8658C_ADDR, Qmi8658Register_Gx_L , 6)
    # cambio por micropython https://docs.micropython.org/en/latest/library/builtins.html#int.from_bytes
    gx = int.from_bytes(accel_data[0:2], 'little')
    gy = int.from_bytes(accel_data[2:4], 'little')
    gz = int.from_bytes(accel_data[4:6], 'little')
    print("Giroscopio X: {}, Y: {}, Z: {}".format(gx, gy, gz))    
    
    
    time.sleep(0.5)