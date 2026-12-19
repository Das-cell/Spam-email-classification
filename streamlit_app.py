
import streamlit as st
import joblib

# Load trained model
model = joblib.load("spam_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Spam Email Classifier",
    page_icon="📧",
    layout="centered"
)

# Application title
st.title("📧 Spam Email Classification")

st.write(
    "Enter an email or message below "
    "to check whether it is Spam or Legitimate."
)

# Message input
message = st.text_area(
    "Enter your message:",
    height=150,
    placeholder="Type your email or message here..."
)

# Prediction button
if st.button("Check Message"):

    if message.strip() == "":
        st.warning("Please enter a message.")

    else:
        # Predict message
        prediction = model.predict([message])[0]

        # Get probabilities
        classifier = model.named_steps["classifier"]
        probabilities = classifier.predict_proba(
            model.named_steps["tfidf"].transform([message])
        )[0]

        classes = classifier.classes_

        spam_probability = probabilities[
            list(classes).index("spam")
        ]

        st.subheader("Prediction Result")

        if prediction == "spam":
            st.error("🚨 This message is SPAM!")

        else:
            st.success("✅ This message is LEGITIMATE (HAM).")

        st.write(
            f"Spam Probability: {spam_probability * 100:.2f}%"
        )
