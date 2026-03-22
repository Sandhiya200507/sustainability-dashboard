import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Sustainability Dashboard")

data = pd.read_csv("data.csv")

st.write(data)

initial = data['CO2_Emission'][0]
latest = data['CO2_Emission'].iloc[-1]
reduction = ((initial - latest) / initial) * 100

st.write("CO2 Reduction %:", reduction)

initial_cost = data['Cost'][0]
latest_cost = data['Cost'].iloc[-1]
savings = initial_cost - latest_cost

st.write("Cost Savings:", savings)

fig = px.line(data, x='Month', y='Material_Used',
              title='Material Usage Trend')
st.plotly_chart(fig)