import requests
import json

url = "https://jsonplaceholder.typicode.com/posts?utm_source=chatgpt.com"

response = requests.get(url)

if response.status_code == 200 :

    data = response.json()

    with open("out.json","w") as file:
        json.dump(data, file , indent = 4) 

    print("succesful extraction !")

else:

    print(f"API ERROR: {response.status_code}")
