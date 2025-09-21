import streamlit as st
import numpy as np
import joblib
model = joblib.load("heart_disease_model.pkl")
st.set_page_config(page_title="Heart Risk Checker", layout="wide")
if "page" not in st.session_state:
    st.session_state.page = "Home"
col1, col2, col3 = st.columns([3, 0.3, 0.4])
with col1:
   st.markdown("<h4 style='color:white;'>Heart Health Assistant</h4>", unsafe_allow_html=True)
with col2:
    if st.button("Home"):
        st.session_state.page = "Home"
with col3:
    if st.button("Check Risk"):
        st.session_state.page = "Check Risk"
if st.session_state.page == "Home":
    st.markdown("<h2 style='text-align:center; color:crimson;'>Welcome to the Heart Care Predictor</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>This simple tool helps you estimate your risk of heart disease using basic health questions. No strict medical knowledge needed.</p>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1.7], gap="small")
    with col1:
        st.image("heart2.png", width=300)
    with col2:
        st.markdown("""
        <style>
        .outlined-box {
            border: 1px solid #888;
            border-radius: 10px;
            padding: 20px;
            line-height: 1.6;
            font-size: 16px;
            background-color: rgba(0, 0, 0, 0.0);
            margin-top: 10px;
        }
        </style>
        <div class="outlined-box">
            <h3> About HeartCare Predictor</h3>
            <p>
            Heart disease is one of the leading causes of death worldwide, often striking without obvious warning signs.<br>
            But the good news? Most heart conditions are preventable with early awareness and lifestyle changes.
            HeartCare Predictor is your personal guide to better heart health.<br>
            In today’s fast-paced world, we often overlook the subtle signs our body gives us.
            This tool helps you check your heart risk in a simple, user-friendly way — no medical jargon required.<br><br>
            This isn’t a doctor – it’s a smart helper. Always consult your physician for actual diagnosis or treatment.
            </p>
        </div>
        """, unsafe_allow_html=True)
elif st.session_state.page == "Check Risk":
    st.markdown("<h2 style='color:crimson;text-align:center;'>Heart Disease Risk Checker</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Fill out the form below to check your heart disease risk.</p>", unsafe_allow_html=True)
    with st.form("heart_form"):
        col1, col2 = st.columns(2)
        with col1:
            age = st.number_input("Your Age", 1, 120, 45)
            gender = st.selectbox("Gender", ["Male", "Female"])
            chest_pain = st.selectbox("Chest discomfort during activity?", [
                "No discomfort", "Mild discomfort", "Sometimes noticeable", "Severe pain"
            ])
            bp = st.number_input("Blood Pressure (mm Hg)", 80, 200, 120)
            cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 400, 200)
            slope = st.selectbox("ST trend during exercise", ["Improving", "Flat", "Worsening"])
        with col2:
            sugar = st.radio("Is your fasting blood sugar high?", ["Yes", "No"])
            ecg = st.selectbox("ECG result?", ["Normal", "Minor changes", "Major concerns"])
            max_hr = st.number_input("Max Heart Rate", 60, 220, 150)
            angina = st.radio("Chest pain while exercising?", ["Yes", "No"])
            st_depression = st.number_input("ST depression (default 1.0 if unsure)", 0.0, 6.0, 1.0)

        submit = st.form_submit_button("Check My Heart Risk")

    if submit:

        gender = 1 if gender == "Male" else 0
        chest_pain = ["No discomfort", "Mild discomfort", "Sometimes noticeable", "Severe pain"].index(chest_pain)
        sugar = 1 if sugar == "Yes" else 0
        ecg = ["Normal", "Minor changes", "Major concerns"].index(ecg)
        angina = 1 if angina == "Yes" else 0
        slope = ["Improving", "Flat", "Worsening"].index(slope)

        input_data = np.array([[age, gender, chest_pain, bp, cholesterol, sugar,
                                ecg, max_hr, angina, st_depression, slope]])
        prediction = model.predict(input_data)[0]
        st.markdown("---")
        if prediction == 1:
            st.error("You may be at high risk for heart disease.")
            st.markdown("### What You Should Do Next:")
            st.markdown("""
It's important to consult a doctor as soon as possible and change your lifestyle. Here are some recommended tests you can take:

**Medical Tests to Consider:**
- **ECG (Electrocardiogram):** Checks your heart's rhythm and electrical activity.
- **Echocardiogram:** Uses ultrasound to show heart structure and function.
- **TMT (Treadmill Test / Stress Test):** Measures how your heart performs under physical stress.
- **Lipid Profile Test:** Measures cholesterol and triglyceride levels.
- **Blood Sugar Test:** High blood sugar can increase heart risk.
- **Chest X-ray or CT Coronary Angiogram:** May be advised for deeper evaluation.


*Early detection can save lives. Please act now and don’t ignore any symptoms like chest pain, fatigue, or shortness of breath.*
            """)
        else:
            st.success("You are likely at *low risk*. Keep up the healthy lifestyle!")
        st.info("This result is generated by an ML model and not a certified medical diagnosis.")
