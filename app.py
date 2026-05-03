import streamlit as st
import pandas as pd

df = pd.read_csv('final_clustered_data.csv')

st.title("Real Estate Customer Segmentation")

cluster = st.selectbox("Select Cluster", df['Cluster'].unique())

st.write(df[df['Cluster']==cluster])
