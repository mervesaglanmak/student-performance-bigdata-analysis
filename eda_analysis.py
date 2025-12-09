# ============================================
# EXPLORATORY DATA ANALYSIS (EDA)
# ============================================

from snowflake.snowpark.context import get_active_session
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Get active session
session = get_active_session()

# Load the cleaned table
table_name = "PERFORMANCE_ANALYSIS_TABLE"
df_analysis = session.table(table_name).to_pandas()

print("=" * 60)
print("📊 EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ----------------------------------------
# 1. BASIC INFORMATION
# ----------------------------------------
print("\n1️⃣ DATASET SHAPE")
print(f"   Rows: {df_analysis.shape[0]}")
print(f"   Columns: {df_analysis.shape[1]}")

print("\n2️⃣ COLUMN NAMES AND TYPES")
print(df_analysis.dtypes)

print("\n3️⃣ MISSING VALUES CHECK")
print(df_analysis.isnull().sum())

# ----------------------------------------
# 2. STATISTICAL SUMMARY
# ----------------------------------------
print("\n4️⃣ STATISTICAL SUMMARY (Numerical Columns)")
print(df_analysis.describe())

# ----------------------------------------
# 3. CORRELATION ANALYSIS
# ----------------------------------------
print("\n5️⃣ CORRELATION MATRIX")
numerical_cols = df_analysis.select_dtypes(include=['float64', 'int64']).columns
correlation = df_analysis[numerical_cols].corr()
print(correlation)

# ----------------------------------------
# 4. VISUALIZATIONS
# ----------------------------------------

# Visualization 1: Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt='.2f', 
            linewidths=0.5, cbar_kws={"shrink": 0.8})
plt.title('Correlation Heatmap: Study Hours vs Exam Score', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# Visualization 2: Distribution of Exam Scores
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.hist(df_analysis['SCORE'], bins=20, color='skyblue', edgecolor='black')
plt.title('Distribution of Exam Scores', fontsize=12, fontweight='bold')
plt.xlabel('Exam Score')
plt.ylabel('Frequency')
plt.grid(axis='y', alpha=0.3)

# Visualization 3: Distribution of Study Hours
plt.subplot(1, 2, 2)
plt.hist(df_analysis['STUDY_HOURS'], bins=20, color='lightcoral', edgecolor='black')
plt.title('Distribution of Study Hours', fontsize=12, fontweight='bold')
plt.xlabel('Study Hours')
plt.ylabel('Frequency')
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()

# Visualization 4: Boxplot - Score by Parental Support
plt.figure(figsize=(10, 6))
sns.boxplot(data=df_analysis, x='PARENT_SUPPORT', y='SCORE', palette='Set2')
plt.title('Exam Score Distribution by Parental Support Level', fontsize=14, fontweight='bold')
plt.xlabel('Parental Support Level', fontsize=12)
plt.ylabel('Exam Score', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

print("\n" + "=" * 60)
print("✅ EXPLORATORY ANALYSIS COMPLETED")
print("=" * 60)