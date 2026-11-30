
# Fremont Bridge Cycling Analytics

## Project Overview

An end-to-end data analytics project exploring bicycle traffic patterns on the Fremont Bridge in Seattle, Washington.

The project combines data cleaning, data quality validation, exploratory data analysis (EDA), interactive data visualisation and dashboard development using Python.

Originally developed as an academic project for the Data Visualization and Communication module at CCT College Dublin, it has been expanded and refined into a professional data analytics portfolio project.

## Business Objectives

The project aims to:

- Identify peak bicycle traffic hours.
- Compare weekday and weekend traffic patterns.
- Analyse monthly and seasonal variations.
- Compare traffic on the East and West Sidewalks.
- Explore long-term changes in bicycle traffic.
- Support data-driven transport planning and infrastructure management.

## Dataset

Reference source: City of Seattle Open Data.

[Fremont Bridge Bicycle Counter](https://data.seattle.gov/d/65db-xm6k)

Data licence listed by the source: Public Domain.

This project uses a historical dataset covering October 2012 to February 2025.

| Metric | Value |
|---|---:|
| Start date | 2 October 2012 |
| End date | 28 February 2025 |
| Original records | 110,184 |
| Cleaned records | 108,740 |
| Cleaned dataset columns | 11 |
| Total bicycle crossings | 11,481,994 |
| Average crossings per hourly record | 105.59 |

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly Express
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Data Cleaning & Validation

The data preparation process included:

- Initial data inspection.
- Column renaming and datetime conversion.
- Creation of time-based features.
- Missing value identification.
- Removal of 28 records containing missing values.
- Removal of 1,416 identical duplicate records.
- Duplicate timestamp validation.
- Timestamp gap analysis.
- Daylight saving time investigation.
- Validation of total bicycle crossing counts.
- Data consistency checks.

The final cleaned dataset contains no missing values, duplicate records or duplicate timestamps.

Known gaps in the hourly time series were documented rather than filled with artificial values.

## Key Analytical Findings

### Hourly Traffic Patterns

The main traffic peaks occur during morning and evening hours.

The busiest hour is 17:00, with approximately 345.48 crossings per hourly record.

### Weekday vs Weekend

- Weekday average: 120.85 crossings per hour.
- Weekend average: 67.41 crossings per hour.
- Average weekday traffic is 79.29% higher than weekend traffic.

### Seasonal Patterns

Summer is the busiest season, with an average of 146.35 crossings per hour.

Winter has the lowest average, at 65.25 crossings per hour.

Average summer traffic is 124.30% higher than winter traffic.

### Sidewalk Comparison

- East Sidewalk: 57.29% of recorded crossings.
- West Sidewalk: 42.71% of recorded crossings.

### Annual Traffic Trends

- 2019 recorded the highest annual average among full calendar years, at 135.53 crossings per hour.
- Average hourly traffic declined by 35.10% between 2019 and 2020.
- Traffic increased by 29.99% between 2021 and 2024.
- In 2024, average hourly traffic remained 21.64% below the 2019 level.

The decline coincided with the COVID-19 pandemic, although the available data does not establish a causal relationship.

## Interactive Dashboard

The Streamlit dashboard includes four dynamic KPI cards:

- Total Bicycle Crossings
- Average Hourly Crossings
- Peak Hour
- Busiest Season

### Interactive Filters

- Year range slider
- Season filter
- Day type filter
- Reset Filters button

### Dashboard Visualisations

1. Average Bicycle Traffic by Hour
2. Weekday vs Weekend Bicycle Traffic
3. Monthly Bicycle Traffic Pattern
4. East and West Sidewalk Comparison
5. Annual Bicycle Traffic Trend

All visualisations and KPI cards respond to the selected filters.

The dashboard also handles empty selections and partial calendar year selections without generating an error.


## Dashboard Preview

### Dashboard Overview

The main dashboard displays key performance indicators, interactive filters and bicycle traffic patterns.

![Dashboard Overview](screenshots/dashboard_overview.png)

### Monthly Traffic and Sidewalk Comparison

Monthly traffic patterns and average bicycle crossings on the East and West Sidewalks.

![Monthly Traffic and Sidewalk Comparison](screenshots/dashboard_monthly_sidewalk.png)

### Annual Bicycle Traffic Trend

Long-term bicycle traffic trends across full calendar years from 2013 to 2024.

![Annual Bicycle Traffic Trend](screenshots/dashboard_annual_trend.png)

### Interactive Filtering

Example of filtered results for summer weekdays between 2019 and 2024.

![Filtered Dashboard](screenshots/dashboard_filtered.png)


## Project Structure

```text
fremont-bridge-cycling-analytics/
├── app/
│   └── dashboard.py
├── data/
│   └── fremont_cleaned_data.csv
├── notebooks/
├── screenshots/
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Install Dependencies

Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

### 2. Launch the Dashboard

```bash
streamlit run app/dashboard.py
```

Open the local Streamlit address in your browser:

```text
http://localhost:8501
```

### 3. Explore the Analysis

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open the analysis notebook in the `notebooks/` directory.

## Testing & Reproducibility

The project has been tested for:

- Full notebook execution after restarting the Python kernel.
- Data quality and consistency.
- Dashboard filter functionality.
- Empty dataset handling.
- Single-year and partial-year selections.
- Reset Filters functionality.

All performed checks passed in the local development environment.

## Data Limitations

- Bicycle crossings represent recorded crossing events rather than unique cyclists.
- Some hourly observations are missing.
- The treatment of the repeated autumn daylight saving time hour could not be confirmed.
- The years 2012 and 2025 contain partial calendar year data and are excluded from annual trend comparisons.
- Average hourly values are used to improve comparability between periods.
- The analysis identifies patterns but does not establish causal relationships.

## Author

**Oleksandra Bartkiv**

Diploma in Data Analytics for Business (NFQ Level 7)

CCT College Dublin

[LinkedIn](https://www.linkedin.com/in/oleksandra-bartkiv)

[GitHub](https://github.com/Oleksandra-Bartkiv)
