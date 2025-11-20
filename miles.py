import streamlit as st


def miles(zahl1):
    miles = zahl1/1.609
    return miles

st.title("Welcome to my App")
st.header("Have Fun!!")
st.image("milka.jpg", width=400)

eingabe = st.number_input("Please enter your number!")
buttonCalculate = st.button("Calculate!!")

if buttonCalculate: 
    st.write("Das sind die Miles: ", miles(eingabe))