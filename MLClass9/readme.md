One important thing is that whenever we change something in the web pge through streamlit the WHOLE CODE RUNS AGAIN 
FOR EXAMPLE

import streamlit as st

st.title("🎓 Will this student pass?")

print("Hello")

hours = st.slider("Hours studied", 0.0, 10.0, 5.0, step=0.1)
attendance = st.slider("Attendance %", 40, 100, 75)
prev_marks = st.slider("Previous marks", 0, 100, 60)

st.write("You chose:", hours, attendance, prev_marks)

in this code the print("hello ") only runs in terminal so when i change the sliders of the web page the code runs again and that shows up in terminal nd prints hello again
