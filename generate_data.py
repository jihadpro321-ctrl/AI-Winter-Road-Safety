import csv
import random
from pathlib import Path

rng = random.Random(42)
with Path(__file__).with_name('road_data.csv').open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['air_temperature','road_temperature','humidity','precipitation','wind_speed','risk'])
    for _ in range(1500):
        air = round(rng.uniform(-30, 10), 1)
        road = round(max(-35, min(15, air + rng.uniform(-5, 5))), 1)
        humidity = round(rng.uniform(20, 100), 1)
        precipitation = round(rng.uniform(0, 10), 1) if rng.random() < 0.45 else 0
        wind = round(rng.uniform(0, 25), 1)
        # Illustrative labels, not validated meteorological rules.
        if (road <= 0 and (precipitation >= 0.5 or humidity >= 85)) or (air <= 0 and precipitation >= 1 and wind >= 12):
            risk = 'high'
        elif road <= 2 or precipitation >= 2 or wind >= 15:
            risk = 'moderate'
        else:
            risk = 'low'
        writer.writerow([air, road, humidity, precipitation, wind, risk])
