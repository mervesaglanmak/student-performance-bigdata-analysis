
# 1. Import necessary libraries
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col, lit, avg

# 2. Get the active session (Automatically available in Notebooks)
session = get_active_session()

# 3. Read the Raw Data
# We access the table we uploaded earlier.
# Ensure the path matches exactly: Database.Schema.Table
raw_table_name = "DB_STUDENT.PUBLIC.PERFORMANCE_DATA"
df = session.table(raw_table_name)

# Display initial count to verify data load
print(f"Initial Row Count: {df.count()}")

# 4. Data Cleaning and Transformation
# Requirement: Clean data and prepare final table.

# Select specific columns and cast them to correct data types (Float)
df_cleaned = df.select(
    col("HOURS_STUDIED").cast("float").alias("STUDY_HOURS"),
    col("EXAM_SCORE").cast("float").alias("SCORE"),
    col("PARENTAL_INVOLVEMENT").alias("PARENT_SUPPORT")
    # You can add more columns here if needed for further analysis
)

# Handle Missing Values (Imputation Strategy)
# We fill missing scores with a default value (e.g., 75.0) or the calculated average.
average_score = 75.0 
df_final = df_cleaned.fillna({"SCORE": average_score}) \
                     .with_column("DATA_STATUS", lit("CLEANED"))

# 5. Save the Final Table for Analysis
# This table will be used for SQL queries and Dashboarding.
final_table_name = "PERFORMANCE_ANALYSIS_TABLE"
df_final.write.mode("overwrite").save_as_table(final_table_name)

# 6. Verification
print(f"Final Analysis Table Created: {final_table_name}")
df_final.show(5)