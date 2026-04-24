from machine import I2C, Pin
from i2c_lcd import I2cLcd
from time import sleep

# Hardware constants
I2C_ADDR = 0x27
NUM_ROWS = 2
NUM_COLS = 16

# 1. Initialize the I2C bus
i2c = I2C(0, sda=Pin(21), scl=Pin(22), freq=100000)

# 2. Initialize the LCD 
lcd = I2cLcd(i2c, I2C_ADDR, NUM_ROWS, NUM_COLS)

# 3. Execute test sequence
def backlight():

    i = 0
    lcd.backlight_on()
    while i < 10:

        lcd.putstr(str(i))
        sleep(0.5)
        lcd.clear()
        i += 1

    lcd.backlight_off()

