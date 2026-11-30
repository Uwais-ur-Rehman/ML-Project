
import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model

# Load trained RNN model
model = load_model(
    r"E:\Python\Machine Learning_Practice\RNN\rnn_model.keras"
)

st.title("RNN Number Predictor")

st.write("Enter three numbers to predict the next number.")

# Input fields
num1 = st.number_input("First Number", value=12)
num2 = st.number_input("Second Number", value=14)
num3 = st.number_input("Third Number", value=16)

# Predict button
if st.button("Predict"):

    test_data = np.array([num1, num2, num3])

    test_data = test_data.reshape((1, 3, 1))

    prediction = model.predict(test_data, verbose=0)

    st.success("Prediction completed successfully!")
    st.success(f"Predicted value: {prediction[0][0]}")