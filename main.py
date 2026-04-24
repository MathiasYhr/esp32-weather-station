import urequests as requests
import weather_utils
import LCDScreen

url = "https://opendata-download-metfcst.smhi.se/api/category/snow1g/version/1/geotype/point/lon/13.1933/lat/55.7058/data.json"
lcd = LCDScreen.lcd
data_temp = requests.get(url)

# Temperature
target_temp = b'"air_temperature":'
target_rain = b'"probability_of_precipitation":'

found_bytes = weather_utils.slidingWindowBuffers(data_temp, [target_temp, target_rain])
print(found_bytes)

temp_found = weather_utils.find_value(found_bytes[target_temp], '"air_temperature":')
rain_found = weather_utils.find_value(found_bytes[target_rain], '"probability_of_precipitation":')
print(temp_found)
print(rain_found)

lcd.backlight_on()
lcd.putstr(f"Temp: {temp_found} C")

lcd.move_to(0,1)
lcd.putstr(f"Rain%: {rain_found}%")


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