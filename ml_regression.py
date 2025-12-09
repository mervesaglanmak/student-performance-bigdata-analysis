# Simple Linear Regression to predict Exam Score based on Study Hours

# 1. Import Scikit-Learn (Works directly in Snowflake Notebooks)
from sklearn.linear_model import LinearRegression
import pandas as pd

# 2. Get Data from our Cleaned Table
# We convert to Pandas for this simple ML demo
df_ml = session.table("PERFORMANCE_ANALYSIS_TABLE").select("STUDY_HOURS", "SCORE").to_pandas()

# 3. Prepare Data for Training
X = df_ml[["STUDY_HOURS"]]  # Feature: Study Hours
y = df_ml["SCORE"]          # Target: Exam Score

# 4. Train the Model
model = LinearRegression()
model.fit(X, y)

# 5. Display Results
print("--- ML Model Results (Regression) ---")
print(f"Impact of 1 hour of study on Score: {model.coef_[0]:.2f} points")
print(f"Base Score (Intercept): {model.intercept_:.2f}")

# Prediction Example
hours_to_predict = [[15], [25]]
predictions = model.predict(hours_to_predict)
print(f"Predicted Score for 15 hours study: {predictions[0]:.2f}")
print(f"Predicted Score for 25 hours study: {predictions[1]:.2f}")