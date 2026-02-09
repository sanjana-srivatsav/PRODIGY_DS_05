------------#Step 1: Import Libraries--------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# For interactive maps
import folium
from folium.plugins import HeatMap

sns.set_style("whitegrid")

-------------#Step 2: Load Dataset-------------
df = pd.read_csv(r"C:\Users\admin\Documents\Prodigy Infotech\Prodigy_DS_05\Datasets\TrafficAccidents.csv")

df.head()

-------------#Step 3: Understand Data-----------
#Dataset Info
df.info()

#Statistical Summary
df.describe()

#Check Missing Values
df.isnull().sum()

-----------#Step4: Data Cleaning-------------
# Remove spaces from column names
df.columns = df.columns.str.strip()

# Check again
df.head()

-----------#Accident Hotspots----------
-----------#Step5: Exploratory Data Analysis (EDA)------------
#Road Type Distribution
plt.figure(figsize=(8,5))
sns.countplot(x='road_type', data=df)
plt.title("Road Type Distribution")
plt.show()

#Weather Condition Analysis
plt.figure(figsize=(8,5))
sns.countplot(x='weather_condition', data=df)
plt.title("Weather Condition Distribution")
plt.show()

#Lighting (Time of Day) Analysis
plt.figure(figsize=(8,5))
sns.countplot(x='lighting', data=df)
plt.title("Lighting Conditions (Day/Night)")
plt.show()


-----------#Contributing Factors---------------
#Traffic Density vs Road Type
plt.figure(figsize=(8,5))
sns.boxplot(x='road_type', y='traffic_density', data=df)
plt.title("Traffic Density by Road Type")
plt.show()

#Average Speed vs Weather
plt.figure(figsize=(8,5))
sns.boxplot(x='weather_condition', y='avg_speed', data=df)
plt.title("Average Speed by Weather Condition")
plt.show()

#Weather vs Lighting Conditions
sns.countplot(x='weather_condition', hue='lighting', data=df)
plt.title("Weather vs Lighting Conditions")
plt.show() 

#Road Surface Analysis
plt.figure(figsize=(8,5))
sns.countplot(x='road_surface', data=df)
plt.title("Road Surface Conditions")
plt.show()

------------#Step6: Correlation Heatmap--------------
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Between Numerical Variables")
plt.show()





