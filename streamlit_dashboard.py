import streamlit as st
from snowflake.snowpark.context import get_active_session

# 1. Dashboard Title and Config
st.set_page_config(layout="wide")
st.title("📊 Student Performance Analytics Dashboard")
st.write("Analysis of how study hours and parental support impact exam scores.")

# 2. Get Data from Snowflake
# Get active session automatically
session = get_active_session()
# Define the table name using FQN (Fully Qualified Name)
table_name = "DB_STUDENT.PUBLIC.PERFORMANCE_ANALYSIS_TABLE"

# Load data into Pandas for visualization
try:
    df = session.table(table_name).to_pandas()
    
    # 3. Sidebar Filters
    st.sidebar.header("Filter Options")
    
    # Get filter options dynamically from the data
    all_supports = df["PARENT_SUPPORT"].unique()
    selected_support = st.sidebar.multiselect(
        "Select Parental Support Level:",
        options=all_supports,
        default=all_supports
    )

    # Apply Filter
    filtered_df = df[df["PARENT_SUPPORT"].isin(selected_support)]

    # 4. Key Metrics (KPIs)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", len(filtered_df))
    col2.metric("Avg Exam Score", f"{filtered_df['SCORE'].mean():.1f}")
    col3.metric("Avg Study Hours", f"{filtered_df['STUDY_HOURS'].mean():.1f}")

    st.divider()

    # 5. Visualizations (Charts)

    # Chart 1: Study Hours vs Exam Score (Scatter Plot)
    st.subheader("1. Correlation: Study Hours vs. Exam Score")
    st.scatter_chart(
        filtered_df,
        x="STUDY_HOURS",
        y="SCORE",
        color="PARENT_SUPPORT",
        size=20
    )

    # Chart 2: Average Score by Parental Support (Bar Chart)
    st.subheader("2. Impact of Parental Support")
    # Group by support level and calculate the mean
    avg_scores = filtered_df.groupby("PARENT_SUPPORT")["SCORE"].mean()
    st.bar_chart(avg_scores)

    # 6. Raw Data View (Optional)
    with st.expander("View Raw Data"):
        st.dataframe(filtered_df)

except Exception as e:
    st.error(f"An error occurred: {e}")
    st.info("Please ensure that the table is created and exists in the DB_STUDENT.PUBLIC schema.")