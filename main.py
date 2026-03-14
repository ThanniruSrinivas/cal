import streamlit as st

st.title("Calculator Application")

a = st.text_input("Enter A number")
b = st.text_input("Enter B number")

is_clicked = st.button("Add")

if is_clicked:
    st.write(int(a) + int(b))
