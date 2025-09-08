import streamlit as st
import time


st.title("FORM❤️")
st.subheader("✨WELCOME TO AKASH TECHNOLAB✨")
name = st.text_input("Enter Your name")

status = st.radio("Select Gender: ", ('Male', 'Female'))

if (status == 'Male'):
    st.success("Male")
else:
    st.success("Female")

hobbies = st.multiselect("Hobbies: ",
['Dancing', 'Reading', 'Sports'])
st.write("You selected", len(hobbies), 'hobbies')
st.text_input('Email address')
st.date_input('Date of Birth')




if(st.button('Submit')):
    result = name.title()
    st.success(result)

    st.balloons() 