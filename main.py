import weather_utils
import LCDScreen
from machine import Pin
from ir_rx.nec import NEC_8
import time
import buttons



def callback(data, addr, ctrl):
    global current_scene
    if data < 0: # Button is held in
        pass 
    else:
        # 
        if data == buttons.b1:
            current_scene = "1"
        elif data == buttons.b2:
            current_scene = "2"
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
previous_scene = "-1"
current_scene = "1"

#current scene, button as key and display keys as value
scenes = { #Scene 1 = default
    "1": ["Temp:", "Rain%:"] 
} 

def timer(start, duration):
    end = time.time()
    if (start_time == 0):
        return True
    if end - start >= duration:
        return True
    else: 
        return False

start_time = 0          # Set to 0 to force an immediate fetch on boot
fetch_interval = 1800
delay = 3
cached_data = None      # Store the API response here
previous_scene = ""
current_scene = "1"


''' 
for next time - Add a hard cooldown so that when user switches scene, it does not pull new data but uses previous data instead
so that there are not as many requests
'''
while True:

    force_redraw = False  

    if current_scene != previous_scene: # Does not let you update the screen by pressing same scene button again
        if timer(start_time, delay):
            start_time = 0
            force_redraw = True               # The user changed the scene, screen is dirty
            previous_scene = current_scene
        else:
            current_scene = previous_scene

    if current_scene == "1":
        if timer(start_time, fetch_interval) or start_time == 0:
            receiver.close()
            
            cached_data = weather_utils.get_data([b'"air_temperature":', b'"probability_of_precipitation":'])
            start_time = time.time() # Reset the timer
            
            receiver = NEC_8(ir_pin, callback)
            force_redraw = True 

    if force_redraw:
        if current_scene == "1":
            if cached_data: # Ensure data exists before trying to draw it
                handle_data(scenes["1"], cached_data)
                
        elif current_scene == "2":
            LCDScreen.lcd.clear()
            LCDScreen.lcd.putstr("Scene 2 Output")

    time.sleep(0.1)
