import weather_utils
import LCDScreen
from machine import Pin
from ir_rx.nec import NEC_8
import time
import buttons

def callback(data, addr, ctrl):
    if data < 0: # Button is held in
        pass 
    else:
        # 
        if data == buttons.b1:
            data_gotten = weather_utils.get_data([b'"air_temperature":', b'"probability_of_precipitation":'])
            handle_data(current_scene["1"], data_gotten)
            print("Retrieved data")
        elif data == buttons.b2:
            print("b2")
        #print(f"Button Code: {hex(data)}") #Print the clean hexadecimal value of the button

def handle_data(display_keys, data_gotten):
    if data_gotten == "network error":
        LCDScreen.retry(30, "Network Error")
    elif data_gotten == "api error":
        LCDScreen.retry(30, "api error")

    else:
        LCDScreen.display_info(display_keys, data_gotten)

url = "https://opendata-download-metfcst.smhi.se/api/category/snow1g/version/1/geotype/point/lon/13.1933/lat/55.7058/data.json"
lcd = LCDScreen.lcd
ir_pin = Pin(32, Pin.IN)
receiver = NEC_8(ir_pin, callback)

#current scene, button as key and display keys as value
current_scene = { #Scene 1 = default
    "1": ["Temp:", "Rain%:"] 
} 

while True:
    handle_data(["Temp:", "Rain%:"], weather_utils.get_data([b'"air_temperature":', b'"probability_of_precipitation":']))
    time.sleep(1800)
