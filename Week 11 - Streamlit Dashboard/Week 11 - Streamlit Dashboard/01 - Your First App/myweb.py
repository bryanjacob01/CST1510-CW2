import streamlit as st

st.title("welcome to my website")
st.write("This app monitors real repository data.")

st.title("widgets - text_input, slider usage, button")
st.write("this is my streamlit")
st.write("this is my first streamlit app, and it is awesome")
st.write("this is the third line")
name= st.text_input("Your name: ")

if st.button("scan now"):
    st.write("Scanning...")

st.write("the value is:",st.slider("slider", 0, 65, 1, 1))
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count -= 1

st.write("Total clicks:", st.session_state.count)

import pandas as pd

df = pd.DataFrame({
    "name": ["sandesh", "bryan", "srivatsa"],
    "marks": [20, 100, 54],
    "status": ["failed", "passed", "passed"],
})

pass_count=(df["marks"] >= 50).sum()
if pass_count > 0:
    st.success(f"{pass_count} students passed")
else:
    st.warning("No students passed")

slider=st.slider("mark filter")
st.table(df[df["marks"] >= slider])

name_input = st.text_input("Name")
st.table(df[df["name"] == name_input])