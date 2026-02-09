# **📊 Prodigy InfoTech Internship – Task 5**  
# **Traffic Accident Pattern Analysis & Hotspot Visualization**  

---

## **📌 Task Objective**

- Analyze traffic accident data to identify patterns related to road condition, weather, and time of day.
- Visualize contributing factors and understand accident trends to support road safety improvements.

---

## **📁 Dataset**

- The dataset used is a Traffic Accident Dataset containing records of road accidents along with environmental and traffic factors.
- Download Traffic Accidental dataset from Kaggle: https://www.kaggle.com/datasets/dhanyathas/accidental-risk-data

### Key Columns:
- **road_type – Type of road (highway, city, rural, etc.)**
- **weather_condition – Weather during accident**
- **lighting – Day/Night lighting condition**
- **road_surface – Surface condition (dry, wet, etc.)**
- **traffic_density – Traffic level at time of accident**
- **avg_speed – Average vehicle speed**
- **num_lanes - Number of lanes**

---

## **🛠 Tools & Libraries**
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Folium (for interactive maps & heatmaps)

--- 

## **📊 Exploratory Data Analysis (EDA)**

### 1. Road Type Distribution
Shows which road types experience more accidents.

---

### 2. Weather Condition Analysis
Analyzes how weather impacts accident frequency.

---

### 3. Lighting Conditions
Compares accidents during day vs night.

---

### 4. Traffic Density vs Road Type
Boxplot showing how congestion varies across road types.

---

### 5. Average Speed vs Weather
Shows how speed changes under different weather conditions.

---

### 6. Weather vs Lighting
Combined analysis of weather and time of day.

---

### 7. Road Surface Conditions
Identifies accident patterns based on surface quality.

---

### 📊 Correlation Heatmap
- Shows relationships between numerical features such as:
- traffic_density
- avg_speed
- num_lanes

---

## **📂 Project Structure**
Prodigy_DS_Task5/
│
├── TrafficAccidents.csv
├── task5_TrafficAccidentAalysis.ipynb
├── task5_TrafficAccidentAalysis.py
└── README.md

---

## **▶ How to Run**

### **1. Install dependencies**
pip install pandas numpy matplotlib seaborn folium

### **2. Run the script**
python -task5_traffic_analysis.py
       -Or open the notebook and run all cells.

---

## **📈 Conclusion**
- This analysis shows that weather, lighting, road type, and traffic density strongly influence accident patterns.
- Visualizing these factors helps identify high-risk conditions and locations, supporting better road safety planning.

---

## **✨ Author**

**Sanjana S M**

**Prodigy Infotech**
**Data Science Intern**
