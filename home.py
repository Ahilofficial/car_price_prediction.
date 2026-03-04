import streamlit as st

def app():
    st.title("🚗 Car Price Prediction App")

    st.write("""
    This ML web app predicts car prices based on:

    ✔ Engine Size  
    ✔ Horsepower  
    ✔ Car Width  
    ✔ Drive Wheel Type  
    ✔ Manufacturer  
    """)

    st.success("Use the sidebar to navigate!")
