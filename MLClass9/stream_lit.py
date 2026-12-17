# in basic python we say
'''
print("Hello")
age = input("Your age: ")
'''
# in stream lit we use 

import streamlit as st


st.title("My first web app")
st.write("Hello")
age =st.slider("Your_Age? ", 0, 100)