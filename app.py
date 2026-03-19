import streamlit as st
import pandas as pd

st.title("HI KEVIN! 🩷")

# Initialize state
if "step" not in st.session_state:
    st.session_state.step = "main"

# MAIN BUTTON
if st.session_state.step == "main":
    if st.button("Do you love me? 🥺"):
        st.session_state.step = "jobs"

# SUB BUTTONS (after clicking main)
elif st.session_state.step == "jobs":
    st.write("Please choose one of the options below:")

    if st.button("Yes!!!! I LOVE YOU 💕"):
        st.image("https://media1.tenor.com/m/fHbGEBHCaqwAAAAC/tbh-creature-autism-creature.gif")
    if st.button("NO I HATE YOU!!! 😡😡🤬🤬"):
        st.image("https://media1.tenor.com/m/G2C-QoymHjwAAAAC/horror-demon.gif")

    # Back button
    if st.button("⬅ Back"):
        st.session_state.step = "main"