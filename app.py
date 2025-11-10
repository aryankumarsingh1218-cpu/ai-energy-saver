import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.title("AI Tool for Reducing Building Energy Consumption ⚡🏢")

# Load sample data
sample_data = pd.DataFrame({
    'temperature': [28, 32, 34, 35, 29, 33, 36, 30],
    'ac_usage': [1.2, 1.8, 2.0, 2.3, 1.1, 1.9, 2.4, 1.6],
    'fan_usage': [0.4, 0.5, 0.6, 0.5, 0.4, 0.5, 0.6, 0.5],
    'light_usage': [0.2, 0.3, 0.3, 0.4, 0.2, 0.3, 0.3, 0.5],
    'total_energy': [1.8, 2.6, 2.9, 3.2, 1.9, 2.8, 3.3, 2.6]
})

# Train model
X = sample_data[['temperature','ac_usage','fan_usage','light_usage']]
y = sample_data['total_energy']
model = LinearRegression()
model.fit(X, y)

st.header("Energy Prediction")

temp = st.slider("Temperature", 20, 40, 30)
ac = st.slider("AC Usage", 0.0, 3.0, 1.5)
fan = st.slider("Fan Usage", 0.0, 1.0, 0.4)
light = st.slider("Light Usage", 0.0, 1.0, 0.3)

prediction = model.predict([[temp, ac, fan, light]])[0]

st.subheader("Predicted Total Energy Use")
st.write(f"🔋 {prediction:.2f} kWh")

st.header("AI Suggestions")
if ac > 1.8:
    st.write("✅ Reduce AC usage slightly to save energy.")
if light > 0.4:
    st.write("✅ Consider using LED lights or reducing lighting load.")
if temp > 33:
    st.write("✅ Improve ventilation to reduce AC load.")

if prediction > 3.0:
    st.error("⚠️ High energy consumption detected. Try reducing device usage.")
else:
    st.success("✅ Energy usage looks normal.")
