import streamlit as st
import pandas as pd

# Load CSVs for each standard
@st.cache_data
def load_data():
    return {
        '8th': pd.read_csv("class_8.csv"),
        '9th': pd.read_csv("class_9.csv"),
        '10th': pd.read_csv("class_10.csv")
    }

data = load_data()

st.title("📘 Student Record Viewer")

# Dropdown to select standard
standard = st.selectbox("Select Standard", ['8th', '9th', '10th'])

df = data[standard]
st.write(f"Showing records for **{standard} standard**")

# Input: Search by Roll No
roll_search = st.text_input("Search by Roll Number (optional):")

# Input: Filter by Result
result_filter = st.selectbox("Filter by Result (optional)", ["All", "Pass", "Fail"])

# Search logic
if roll_search:
    try:
        roll_no = int(roll_search)
        result_df = df[df['Roll No'] == roll_no]
        if result_df.empty:
            st.warning(" No student found with this roll number.")
        else:
            st.success("Student record found:")
            st.dataframe(result_df)
    except ValueError:
        st.error("Please enter a valid numeric roll number.")

# Filter by result status
elif result_filter != "All":
    filtered_df = df[df["Result"] == result_filter]
    if filtered_df.empty:
        st.warning(f" No students with result: {result_filter}")
    else:
        st.dataframe(filtered_df)

# Show all
else:
    st.dataframe(df)
