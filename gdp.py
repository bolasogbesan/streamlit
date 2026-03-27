import streamlit as st
import pandas as pd

df = pd.read_csv("gdp.csv")

st.title("GDP Viewer")

# Select country
country = st.selectbox("Select Country", df["Country Name"].unique())

# Filter data
filtered = df[df["Country Name"] == country]

# Set Year as index (important!)
filtered = filtered.set_index("Year")

# Plot مباشرة (directly)
st.line_chart(filtered["Value"])