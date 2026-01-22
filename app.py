import streamlit as st
import joblib

st.title("Salary Predictor")

model=joblib.load('lr_model.joblib')

study_hours = st.number_input(label="study_hours",min_value=1.0,max_value=10.0,value=5.0)
experience_years = st.number_input(label="experience_years",min_value=0.0,max_value=10.0,value=3.5)
attendance = st.number_input(label="attendance",min_value=60.0,max_value=110.0,value=70.0)
skill_score = st.number_input(label="skill_score",min_value=40.0,max_value=100.0,value=50.0)
sample=[[study_hours, experience_years, attendance, skill_score]]
if st.button("Predict"):
    prediction = model.predict(sample)[0]
    st.success(f"Predicted salary is {prediction}")