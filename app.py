# this project is going to demonstrate the streamlit application of powe calculator
import streamlit as st

# streamlit ui

st.title("Power Calculator")
st.write("enter a number to calculate to find its square, cube, and fifth power")

n=st.number_input("Enter a number", value=1, step=1)

square = n ** 2
cube = n ** 3
fifth_power = n ** 5

# display_result

st.write(f"The square of {n} is: {square}")
st.write(f"The cube of {n} is: {cube}") 
st.write(f"The fifth power of {n} is: {fifth_power}")