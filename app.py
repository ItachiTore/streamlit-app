import streamlit as st

st.title("Deployment Lab Streamlit App")

name = st.text_input("Enter your name:")

if name:
    st.success(f"Hello, {name}! Welcome to my Streamlit app.")
else:
    st.info("Please type your name above.")