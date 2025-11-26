# US Traffic Accident Analysis 🚗💥

This project performs Exploratory Data Analysis (EDA) on a dataset of US traffic accidents to identify patterns related to road conditions, weather, and time of day.

**Completed as part of the SkillCraft Technology Internship (Task 04).**

## ⚠️ Data Availability Note
**The dataset (`US_Accidents_March23.csv`) is not included in this repository.** GitHub has a strict file size limit of 100MB, and the accident dataset exceeds this size. To run this project locally:

1.  **Download the data:** Visit [Kaggle: US Accidents](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents).
2.  **Unzip the file:** Extract the CSV from the downloaded ZIP.
3.  **Place the file:** Move `US_Accidents_March23.csv` into this project folder (the same folder as `accident.py`).

## 📊 Project Overview
The script analyzes a large dataset of traffic accidents to visualize:
1.  **Time of Day Analysis:** Identifying peak accident hours.
2.  **Weather Impact:** Analyzing how weather conditions correlate with accident frequency.
3.  **Geospatial Hotspots:** A heatmap visualizing accident locations using Latitude and Longitude.

## 📁 Dataset
**Note:** The dataset used (`US_Accidents_March23.csv`) is too large to be hosted directly on GitHub.

**How to run this project:**
1.  Download the dataset from Kaggle: [US Accidents (2016 - 2023)](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)
2.  Unzip the file and place `US_Accidents_March23.csv` in the same directory as the python script.

## 🛠️ Technologies Used
* **Python**
* **Pandas** (Data Manipulation)
* **Seaborn & Matplotlib** (Static Visualization)
* **Folium** (Interactive Geospatial Maps)

## 📈 Key Insights
* **Rush Hour:** A significant spike in accidents is observed between 7-9 AM and 4-6 PM.
* **Weather:** While most accidents happen in clear weather (due to volume), rain and snow show high severity rates relative to occurrence.
