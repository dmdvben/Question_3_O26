import os
from datetime import datetime

import pandas as pd
from dotenv import load_dotenv

from bikes_functions import get_bikes

# The key of /bikes, from the file .env in this folder
load_dotenv(override=True)

# The counts of the three stations in weeks 49 and 50: one row per station and day
stations = [1, 2, 3]
weeks = [49, 50]
rows = []
for station in stations:
    for week in weeks:
        data = get_bikes(station, week)
        fetch_time = datetime.now().replace(microsecond=0)
        # THE COUNTS ARE IN THE LIST UNDER THE KEY "days", WITH ONE DICTIONARY PER DAY
        for day in data:
            # EACH ROW SHOULD ALSO HOLD THE WEEK
            rows.append({
                "station": station,
                "date": day["date"],
                "bikes": day["bikes"],
                "temperature": day["temperature"],
                "rain_mm": day["rain_mm"],
                "fetch_time": fetch_time,
            })

df = pd.DataFrame(rows)
os.makedirs("data", exist_ok=True)
df.to_csv("data/bikes.csv", index=False)
print(df)
