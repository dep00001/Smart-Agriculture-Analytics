CREATE DATABASE agriculture_db;
USE agriculture_db;

CREATE TABLE agriculture_data (
    Month VARCHAR(10),
    Year INT,
    State VARCHAR(50),
    District VARCHAR(50),
    Crop VARCHAR(30),
    Season VARCHAR(20),
    Area_Acres INT,
    Rainfall_mm INT,
    Temperature_C INT,
    Fertilizer_Used_kg INT,
    Pesticide_Used_kg INT,
    Yield_Tonnes FLOAT,
    Market_Price_per_Tonne INT,
    Total_Revenue FLOAT,
    Farmer_Income FLOAT,
    Weather_Impact VARCHAR(20)
);

SELECT COUNT(*) FROM agriculture_data;

