import streamlit as st

st.set_page_config(page_title="My Databricks App", page_icon="🧱")

st.title("🧱 My Databricks App")
st.write("Deployed from GitHub to Databricks Apps.")

name = st.text_input("Your name")
if name:
    st.success(f"Hello, {name}!")
