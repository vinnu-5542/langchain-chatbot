import streamlit as st

st.set_page_config(page_title="Test App")

st.title("Hello Vinay!")

st.write("Streamlit is working successfully.")

name = st.text_input("Enter your name")

if name:
    st.success(f"Welcome {name}!")