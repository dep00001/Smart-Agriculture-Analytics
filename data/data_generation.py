import pandas as pd
import random


months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
years = [2023, 2024]
states = ["Uttar Pradesh", "Punjab", "Maharashtra", "Bihar", "Madhya Pradesh"]
districts = ["District A", "District B", "District C"]
crops = ["Wheat", "Rice", "Maize", "Sugarcane", "Cotton"]
seasons = ["Rabi", "Kharif", "Zaid"]

data = []


for year in years:
    for month in months:
        for i in range(9):
            crop = random.choice(crops)
            area = random.randint(5, 50)
            rainfall = random.randint(20, 300)
            temp = random.randint(15, 40)
            fertilizer = random.randint(20, 200)
            pesticide = random.randint(1, 20)
            yield_tonnes = round(area * random.uniform(0.8, 2.5), 2)
            price = random.randint(1500, 5000)
            revenue = yield_tonnes * price
            income = revenue - random.randint(5000, 20000)

            if rainfall > 150:
                weather = "Good"
            elif rainfall > 70:
                weather = "Moderate"
            else:
                weather = "Bad"

            data.append([
                month,
                year,
                random.choice(states),
                random.choice(districts),
                crop,
                random.choice(seasons),
                area,
                rainfall,
                temp,
                fertilizer,
                pesticide,
                yield_tonnes,
                price,
                revenue,
                income,
                weather
            ])


columns = [
    "Month","Year","State","District","Crop","Season",
    "Area_Acres","Rainfall_mm","Temperature_C",
    "Fertilizer_Used_kg","Pesticide_Used_kg",
    "Yield_Tonnes","Market_Price_per_Tonne",
    "Total_Revenue","Farmer_Income","Weather_Impact"
]

df = pd.DataFrame(data, columns=columns)


df.to_csv("Agriculture_Data.csv", index=False)

print("Agriculture_Data.csv file successfully created!")
print("Total Rows:", len(df))
