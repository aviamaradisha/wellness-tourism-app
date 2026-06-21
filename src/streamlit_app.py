import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Wellness Tourism Package Prediction")

st.title("Wellness Tourism Package Prediction")

model = joblib.load("/app/best_model.pkl")

# User inputs
age = st.number_input("Age", min_value=18, max_value=100, value=35)

city_tier = st.selectbox("City Tier", [1, 2, 3])

duration_of_pitch = st.number_input(
    "Duration Of Pitch",
    min_value=1,
    max_value=100,
    value=15
)

number_of_trips = st.number_input(
    "Number Of Trips",
    min_value=0,
    max_value=50,
    value=2
)

monthly_income = st.number_input(
    "Monthly Income",
    min_value=0,
    value=50000
)

if st.button("Predict"):

    input_df = pd.DataFrame({
        "Age": [age],

        # Label Encoded Features
        "TypeofContact": [1],            # Self Enquiry
        "CityTier": [city_tier],
        "DurationOfPitch": [duration_of_pitch],
        "Occupation": [2],              # Salaried
        "Gender": [2],                  # Male
        "NumberOfPersonVisiting": [2],
        "NumberOfFollowups": [2],
        "ProductPitched": [0],          # Basic
        "PreferredPropertyStar": [3],
        "MaritalStatus": [2],           # Single
        "NumberOfTrips": [number_of_trips],
        "Passport": [1],
        "PitchSatisfactionScore": [3],
        "OwnCar": [1],
        "NumberOfChildrenVisiting": [0],
        "Designation": [1],             # Executive
        "MonthlyIncome": [monthly_income]
    })

    try:
        prediction = model.predict(input_df)

        st.success(f"Prediction: {prediction[0]}")

        if prediction[0] == 1:
            st.success(
                "Customer is likely to purchase the wellness tourism package."
            )
        else:
            st.warning(
                "Customer is unlikely to purchase the wellness tourism package."
            )

    except Exception as e:
        st.error(str(e))
