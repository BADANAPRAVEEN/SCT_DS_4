import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap

# 1. Load the Data
# Replace 'cleaned_accident_data.csv' with your actual file name
file_path = 'US_Accidents_March23.csv' 
try:
    df = pd.read_csv(file_path)
    print("Data Loaded Successfully!")
except FileNotFoundError:
    print("File not found. Please check the path.")
    exit()

# Quick look at data
print(df.head())
print(df.columns)

# 2. Data Cleaning & Preparation
# Convert 'Start_Time' to datetime format to extract hour/day
# Note: Adjust 'Start_Time' to whatever your time column is named
if 'Start_Time' in df.columns:
    df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
    df['Hour'] = df['Start_Time'].dt.hour
    df['Day_of_Week'] = df['Start_Time'].dt.day_name()

# Drop rows with missing values in key columns to avoid errors
df = df.dropna(subset=['Start_Lat', 'Start_Lng', 'Weather_Condition', 'Hour'])

# --- VISUALIZATION 1: Time of Day Analysis ---
plt.figure(figsize=(10, 6))
sns.histplot(df['Hour'], bins=24, kde=True, color='orange')
plt.title('Accidents by Time of Day')
plt.xlabel('Hour of the Day (0-23)')
plt.ylabel('Number of Accidents')
plt.xticks(range(0, 24))
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# --- VISUALIZATION 2: Weather Conditions ---
# We take the top 10 weather conditions to keep the chart readable
top_weather = df['Weather_Condition'].value_counts().head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_weather.values, y=top_weather.index, palette='coolwarm')
plt.title('Top 10 Weather Conditions Contributing to Accidents')
plt.xlabel('Number of Accidents')
plt.ylabel('Weather Condition')
plt.show()

# --- VISUALIZATION 3: Accident Hotspots (Geospatial) ---
# OPTION A: Simple Scatter Plot (Good for static reports)
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Start_Lng', y='Start_Lat', data=df, alpha=0.1, s=10)
plt.title('Accident Hotspots (Scatter Plot)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# OPTION B: Interactive Map using Folium (Professional Grade)
# We use a sample of 1000 points to prevent the browser from crashing if data is huge
sample_df = df.sample(int(0.1 * len(df))) if len(df) > 10000 else df

lat_lon_pairs = list(zip(list(sample_df['Start_Lat']), list(sample_df['Start_Lng'])))
map_obj = folium.Map(location=[sample_df['Start_Lat'].mean(), sample_df['Start_Lng'].mean()], zoom_start=5)

# Add HeatMap layer
HeatMap(lat_lon_pairs).add_to(map_obj)

# Save the map as an HTML file
map_obj.save("accident_hotspots.html")
print("Interactive map saved as 'accident_hotspots.html'. Open this file in your browser!")