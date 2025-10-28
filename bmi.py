import streamlit as st

st.title("BMI Calculator")

# Input fields
age = st.number_input("Enter your age", min_value=1, max_value=120, step=1)
gender = st.selectbox("Select your gender", ["Male", "Female", "Other"])
weight = st.number_input("Enter your weight in kg", min_value=1.0, max_value=300.0, step=0.1)
height = st.number_input("Enter your height in cm", min_value=50.0, max_value=250.0, step=0.1)

# Button to calculate BMI
if st.button("Calculate BMI"):
    if age > 0 and weight > 0 and height > 0:
        height_m = height / 100  # Convert cm to meters
        bmi = weight / (height_m ** 2)

        # Gender-based message
        if gender == "Male":
            relation = "Brother"
        elif gender == "Female":
            relation = "Sister"
        else:
            relation = "Friend"

        st.success(f"Your BMI is: {bmi:.2f}")
        
        # BMI category
        if bmi < 18.5:
            st.info("You are underweight")
        elif 18.5 <= bmi < 24.9:
            st.info("You have a normal weight")
        elif 25 <= bmi < 29.9:
            st.info("You are overweight")
        else:
            st.info("You are obese")

        # Friendly message at the end
        st.write(f"Take care, {relation}! 💪")
    else:
        st.warning("Please enter valid age, weight, and height")
