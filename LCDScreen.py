from machine import I2C, Pin
from lcd_lib.i2c_lcd import I2cLcd
from time import sleep


# Hardware constants
I2C_ADDR = 0x27
NUM_ROWS = 2
NUM_COLS = 16

# Initialize the I2C bus
i2c = I2C(0, scl=Pin(27), sda=Pin(26), freq=100000)

lcd = I2cLcd(i2c, I2C_ADDR, NUM_ROWS, NUM_COLS)

def retry(length, error_message):
        
    lcd.clear()
    lcd.move_to(0,0)
    lcd.putstr(error_message)
    lcd.move_to(0, 1) # Second row
    lcd.putstr("Restarting: ")

    while length >= 0:
        lcd.move_to(12, 1) # Space where number starts
        lcd.putstr(str(length) + " ")
        sleep(1)
        length -= 1

def display_info(keys, info): #Keys are what the info
    lcd.clear()
    lcd.backlight_on()
    for i, key in enumerate(keys):
        
        lcd.putstr(key + " ")
        lcd.putstr(info[i])

        lcd.move_to(0,1)

