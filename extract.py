
import requests
from sqlalchemy.dialects.postgresql import JSONB
import os
import pandas as pd
from sqlalchemy import create_engine

url = "https://api.open-meteo.com/v1/forecast?latitude=28.2394,51.5085,-34&longitude=75.6403,-0.1257,-64&daily=weather_code,sunrise,sunset,uv_index_clear_sky_max&hourly=temperature_2m&current=temperature_2m"


response = requests.get(url)

if response.status_code == 200 :

    data = response.json()

    with open("weather.json w") as file:
        json.dump(data, file , indent = 4) 

    print("succesful extraction !")

else:

    print(f"API ERROR: {response.status_code}")

###loading the data###

#converting the json response into dataframe

raw_data = data
#print(raw_data)
df = pd.DataFrame(raw_data)

#ADDING A TIMESTAMP ROW
#df["ingested_at"] = pd.Timestamp.utcnow()

#creating the connection_string
db_url = "postgresql+psycopg://postgres:postgres@localhost:5432/weather_db"
engine = create_engine(db_url)

json_cols = {
    "current_units": JSONB,
    "current": JSONB,
    "hourly_units": JSONB,
    "hourly": JSONB,
    "daily_units": JSONB,
    "daily": JSONB,
}

df.to_sql(
    name="trial_weather_table_1",
    con=engine,
    if_exists="append",
    index=False,
    method="multi",
    chunksize=1000,
    dtype=json_cols,  
)

print(f"{len(df)} rows were inserted successfully !")


 