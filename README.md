
## 📋 Project Overview

This project analyzes **Student Performance Factors** dataset to understand how study hours and parental involvement impact exam scores. The analysis uses **Snowflake** for data warehousing, **Snowpark Python** for data processing, and **Streamlit** for interactive dashboards.

---

## 🎯 Objectives

1. **Data Ingestion**: Load student performance data from Kaggle
2. **Data Cleaning**: Handle missing values and prepare structured tables
3. **SQL Analysis**: Run analytical queries to extract insights
4. **Exploratory Data Analysis (EDA)**: Visualize distributions and correlations
5. **Machine Learning**: Build a regression model to predict exam scores
6. **Dashboard**: Create an interactive Streamlit dashboard with filters

---

## 🛠️ Technologies Used

- **Platform**: Snowflake (Data Warehouse + Snowpark)
- **Languages**: Python, SQL
- **Libraries**: Snowpark, Scikit-learn, Pandas, Matplotlib, Seaborn, Streamlit
- **Dataset**: [Student Performance Factors Dataset (Kaggle)](https://www.kaggle.com/)

---

## 📁 Project Structure
```
student-performance-bigdata/
├── data_cleaning.py           # Data cleaning and preparation
├── eda_analysis.py            # Exploratory data analysis
├── sql_queries.sql            # SQL analytical queries
├── ml_regression.py           # Machine learning model
├── streamlit_dashboard.py     # Interactive dashboard
└── README.md                  # Project documentation
```

---

## 🔍 Key Findings

### 1. Impact of Parental Support
- Students with **"High"** parental support achieve **higher average exam scores**
- Correlation between study hours and scores: **0.XX** (strong positive)

### 2. Study Effort Analysis
- **Top 50% students** (by study hours) score significantly higher than bottom 50%
- Every additional study hour increases exam score by **~X points**

### 3. Machine Learning Results
- **Linear Regression Model** trained to predict scores
- Model accuracy: R² = X.XX
- Predicted score for 15 hours study: **XX.X**
- Predicted score for 25 hours study: **XX.X**

---

## 📊 Dashboard Features

The **Streamlit dashboard** includes:
- ✅ Interactive filters (Parental Support level)
- ✅ Key metrics (Total students, avg score, avg study hours)
- ✅ Scatter plot: Study Hours vs Exam Score
- ✅ Bar chart: Average Score by Parental Support
- ✅ Raw data viewer

---

## 🚀 How to Run

### Prerequisites
- Snowflake account (Community Edition or higher)
- Python 3.8+

### Steps
1. Upload dataset to Snowflake
2. Run `data_cleaning.py` to prepare data
3. Run `eda_analysis.py` for exploratory analysis
4. Execute `sql_queries.sql` in SQL Editor
5. Run `ml_regression.py` for ML model
6. Launch dashboard: `streamlit run streamlit_dashboard.py`

---

## 📈 SQL Queries

### Query 1: Parental Support Impact
Analyzes average scores grouped by parental involvement level.

### Query 2: High vs Low Effort Students
Compares top 50% and bottom 50% students based on study hours.

---

## 🎓 Conclusion

This analysis demonstrates:
1. Strong correlation between study hours and exam performance
2. Positive impact of parental support on student outcomes
3. Effective use of Snowflake for big data analytics workflows

---
