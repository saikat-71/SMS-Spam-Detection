
import streamlit as st
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

# Load trained model
MODEL_PATH = (
    Path(__file__).parent
    / "models"
    / "spam_model.joblib"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# Application heading
st.title("📩 SMS Spam Detector")

st.write(
    "Enter an SMS message below to check "
    "whether it is Spam or Ham."
)

st.divider()

# Input
message = st.text_area(
    "Enter your SMS message",
    placeholder="Type your SMS here...",
    height=150
)

# Prediction
if st.button("Check Message", use_container_width=True):

    if not message.strip():

        st.warning("Please enter a message first.")

    else:

        prediction = model.predict([message])[0]

        st.subheader("Prediction Result")

        if prediction == 1:

            st.error("🚨 SPAM MESSAGE DETECTED")

            st.write(
                "This message has been classified "
                "as Spam by the machine learning model."
            )

        else:

            st.success("✅ HAM - NOT SPAM")

            st.write(
                "This message has been classified "
                "as a legitimate message."
            )

st.divider()

st.caption(
    "SMS Spam Detection | Machine Learning Project"
)

st.caption(
    "Note: Predictions are model estimates, "
    "not guaranteed classifications."
)