import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="🎓",
    layout="wide"
)
st.title("🎓 Student Performance Analyzer")
st.write("Analyze student marks and performance easily")

#sample data
data={
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohit"],
    "Python": [85, 90, 78, 95, 65],
    "Java": [80, 85, 88, 92, 70],
    "Database": [75, 95, 82, 89, 60]
}
df=pd.DataFrame(data)
st.subheader("Student Records")
st.dataframe(df,use_container_width=True)

#calculate total and average
subjects= ["Python","Java","Database"]
df["Total"]=df[subjects].sum(axis=1)
df["Average"]=df[subjects].mean(axis=1)

col1,col2,col3=st.columns(3)
with col1:
    st.metric("Total Students",len(df))
with col2:
    st.metric("Class Average",round(df["Average"].mean(),2))
with col3:
    st.metric("Highest marks",df["Total"].max())
st.subheader("Subject Performance")
chart=px.bar(
    df,
    x="Name",
    y=subjects,
    barmode="group",
    title="Student Subject wise Marks"

)
st.plotly_chart(chart,use_container_width=True)
st.success("Your analysis is ready!!!")