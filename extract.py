
import requests
import json
import os 

url = "https://api.open-meteo.com/v1/forecast?latitude=28.2394,51.5085,-34&longitude=75.6403,-0.1257,-64&daily=weather_code,sunrise,sunset,uv_index_clear_sky_max&hourly=temperature_2m&current=temperature_2m"


response = requests.get(url)

if response.status_code == 200 :

    data = response.json()

    with open("weathe. w") as file:
        json.dump(data, file , indent = 4) 

    print("succesful extraction !")

else:

    print(f"API ERROR: {response.status_code}")


 