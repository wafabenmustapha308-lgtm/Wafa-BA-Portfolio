import streamlit as st
import pandas as pd
import plotly.express as px

# 1. LOAD DATA (The Data Analyst Way)
@st.cache_data
def load_cv_data():
    return pd.read_csv("cv_data.csv")

df = load_cv_data()

st.title("Wafa Ben Mustapha | Data-Driven Portfolio")

# 2. FILTER DATA
st.sidebar.header("Filter by Section")
selection = st.sidebar.multiselect(
    "Select sections to view:",
    options=df["Section"].unique(),
    default=df["Section"].unique()
)

filtered_df = df[df["Section"].isin(selection)]

# 3. DISPLAY AS INTERACTIVE CARDS
st.subheader("Professional Highlights")
for index, row in filtered_df.iterrows():
    with st.expander(f"{row['Role_or_Skill']}"):
        st.write(f"**Details:** {row['Description']}")
        if pd.notna(row['Impact_Metric']):
            st.success(f"📈 **Key Result:** {row['Impact_Metric']}")

# 4. VISUALIZE SKILLS
if "Skill" in selection:
    st.subheader("Technical Proficiency")
    skill_df = df[df["Section"] == "Skill"]
    # Create a quick bar chart from your CSV data
    fig = px.bar(skill_df, x="Role_or_Skill", title="Hard Skills Overview")
    st.plotly_chart(fig)