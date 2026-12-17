import streamlit as st

st.title("🎓 Will this student pass?")

# Slider is what we slide to put in our values 
# its minimum is 0.0, maximum is 10.0, and the initial value would be 5.0 and it will slide with value chanege of 0.1

hours = st.slider("Hours studied", 0.0, 10.0, 5.0, step=0.1)
attendance = st.slider("Attendance %", 40, 100, 75)
prev_marks = st.slider("Previous marks", 0, 100, 60)

st.write("You chose:", hours, attendance, prev_marks)
