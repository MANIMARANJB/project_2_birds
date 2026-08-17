# 🐦 Bird Species Insights

An interactive **Bird Monitoring Analytics Dashboard** built with **Python, Streamlit, MySQL, Pandas, and Plotly**.

The application provides an interactive way to explore bird observations across **Forest** and **Grassland** habitats through filters, KPIs, and multiple visualizations.

## 📊 Project Overview

Bird Species Insights is designed to analyze bird-monitoring data collected from different natural habitats.

The dashboard allows users to:

* Explore Forest and Grassland observations
* Analyze bird species distribution
* Compare observations across administrative units
* Identify frequently observed bird species
* Analyze identification methods
* Explore observation distance
* Analyze weather conditions
* Examine disturbance levels
* Study temperature and humidity patterns
* Filter data interactively
* Compare habitat-level insights

## 🖥️ Dashboard Features

### 🏠 Interactive Dashboard

The dashboard provides:

* Professional business-style UI
* Interactive sidebar filters
* KPI cards
* Multiple Plotly visualizations
* Forest and Grassland dataset selection
* Habitat comparison
* Dynamic charts based on selected filters

### 🔎 Filters

Users can filter the dashboard using:

* Administrative Unit
* Site
* Bird Species
* Identification Method
* Observation Distance
* Sky Condition
* Wind Condition
* Disturbance Level

The charts and KPI values update automatically based on the selected filters.

## 📈 Visualizations

The dashboard uses different visualization types instead of relying only on bar charts.

Examples include:

* 🥧 Donut charts
* 📊 Horizontal bar charts
* 📈 Distribution charts
* 🔥 Heatmaps
* 📦 Box plots
* 📉 Trend visualizations
* 🔵 Scatter plots
* 📊 KPI cards
* 🗺️ Location/administrative-unit comparisons

### Example Insights

The dashboard can answer questions such as:

* Which bird species are observed most frequently?
* Which administrative unit has the highest number of observations?
* Which sites have the most bird observations?
* Which identification method is used most often?
* What observation distance is most common?
* How are observations distributed across sky conditions?
* How does disturbance affect observations?
* What are the temperature and humidity patterns?
* How do Forest and Grassland habitats differ?

## 🗂️ Datasets

The project contains two primary datasets:

### 🌲 Forest

The Forest dataset contains bird observations collected from forest habitats.

Key information includes:

* Administrative Unit
* Site
* Plot
* Bird Species
* Scientific Name
* Identification Method
* Observation Distance
* Temperature
* Humidity
* Sky
* Wind
* Disturbance
* Observation Duration
* Extended Observation

### 🌾 Grassland

The Grassland dataset contains bird observations collected from grassland habitats.

The same dashboard framework is used to explore and compare the two habitats.

## 🗄️ MySQL Database

The dashboard retrieves data directly from MySQL.

Database:

```text
project_Birds_species
```

Tables:

```text
forest
BIRD_GRASSLAND
```

The application uses `PyMySQL` for database connectivity and Pandas for loading SQL query results.

## 🛠️ Technologies Used

| Technology | Purpose                    |
| ---------- | -------------------------- |
| Python     | Application development    |
| Streamlit  | Interactive dashboard      |
| MySQL      | Data storage               |
| PyMySQL    | MySQL connectivity         |
| Pandas     | Data manipulation          |
| NumPy      | Numerical operations       |
| Plotly     | Interactive visualizations |

## 📁 Project Structure

```text
bird-species-insights/
│
├── bird.py
├── README.md
├── requirements.txt
│
└── assets/
    └── dashboard_screenshot.png
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/bird-species-insights.git
cd bird-species-insights
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
numpy
plotly
pymysql
```

## 🗄️ Database Configuration

Update the MySQL connection in `bird.py` according to your local database configuration.

Example:

```python
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        port=3306,
        database="project_Birds_species"
    )
```

> **Important:** Do not upload your actual MySQL password to GitHub. Use environment variables or Streamlit secrets for production/deployment.

## ▶️ Run the Dashboard

Start the Streamlit application with:

```bash
streamlit run bird.py
```

The dashboard will open in your browser.

## 🧹 Data Quality & EDA

Before building the dashboard, the datasets were explored and cleaned.

The analysis included:

* Dataset structure
* Data types
* Missing-value analysis
* Duplicate detection
* Outlier analysis
* Temperature analysis
* Humidity analysis
* Observation duration analysis
* Categorical analysis
* Species distribution
* Administrative-unit distribution
* Identification methods
* Observation distance
* Weather conditions
* Disturbance analysis

For the Forest dataset, duplicate records were identified and removed, while the remaining missing `AcceptedTSN` values were retained because they represented a very small portion of the dataset.

## 🎯 Project Goals

The main goals of this project are to:

1. Transform raw bird-monitoring data into meaningful insights.
2. Build an interactive analytics dashboard.
3. Explore differences between Forest and Grassland habitats.
4. Provide easy-to-understand visualizations.
5. Demonstrate practical skills in Python, SQL, EDA, and Streamlit.
6. Create a portfolio-ready Data Analytics project.

## 🚀 Future Improvements

Possible future enhancements include:

* Advanced habitat comparison
* More geographic visualizations
* Automated data refresh
* Export filtered data to CSV
* Downloadable reports
* Additional bird population metrics
* Deployment using Streamlit Community Cloud
* Improved database security using environment variables
* User authentication

## 👨‍💻 Author

**Manimaran JB**

Data Analytics / Data Science Project

### Skills Demonstrated

`Python` · `Pandas` · `NumPy` · `SQL` · `MySQL` · `Streamlit` · `Plotly` · `EDA` · `Data Visualization`

## ⭐ Project Highlights

> **Bird Species Insights** combines SQL, Python, Exploratory Data Analysis, and interactive visualization into a single dashboard for analyzing bird-monitoring data across different habitats.

If you find this project useful, consider giving the repository a ⭐.
