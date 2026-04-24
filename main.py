import urequests as requests
import weather_utils
import LCDScreen
import time

url = "https://opendata-download-metfcst.smhi.se/api/category/snow1g/version/1/geotype/point/lon/13.1933/lat/55.7058/data.json"
lcd = LCDScreen.lcd

def retry(length, error_message):
        
    lcd.clear()
    lcd.move_to(0,0)
    lcd.putstr(error_message)
    lcd.move_to(0, 1) # Second row
    lcd.putstr("Restarting: ")

    while length >= 0:
        lcd.move_to(12, 1) # Space where number starts
        lcd.putstr(str(length) + " ")
        time.sleep(1)
        length -= 1


while True:

    try:
        request = requests.get(url)
    except OSError as e:
        print(f"Network Error: Details: {e}")
        retry(30, "Network Error")
        continue

    if request.status_code != 200:
        print(f"API Error: Details: {request.status_code}")
        request.close()
        retry(30, "API Error")
        continue

    # Temperature
    target_temp = b'"air_temperature":'
    target_rain = b'"probability_of_precipitation":'

    found_bytes = weather_utils.slidingWindowBuffers(request, [target_temp, target_rain])
    print(found_bytes)

    temp_found = weather_utils.find_value(found_bytes[target_temp], '"air_temperature":')
    rain_found = weather_utils.find_value(found_bytes[target_rain], '"probability_of_precipitation":')
    print(temp_found)
    print(rain_found)

    lcd.clear()
    lcd.backlight_on()
    lcd.putstr(f"Temp: {temp_found} C")

    lcd.move_to(0,1)
    lcd.putstr(f"Rain%: {rain_found}%")
    
    time.sleep(1800) # Half hour
    


'''
OLD VERSION USING OLD WINDOWSLIDINGBUFFER

lcd.backlight_on()
lcd.putstr(f"Temp: {temp_found} C")



# Chance of rain

data_rain = requests.get(url)

found_bytes = weather_utils.slidingWindowBuffer(data_rain, b'"probability_of_precipitation":')
rain_found = weather_utils.find_value(found_bytes, '"probability_of_precipitation":')
lcd.move_to(0,1)
lcd.putstr(f"Chance rain: {rain_found}%")




'''