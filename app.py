import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# Page configuration
st.set_page_config(page_title="Spam Detector", page_icon="📧", layout="centered")

st.title("📧 Spam Email Classifier")
st.markdown("### AI-based Spam Detection System")

# Sample dataset
data = {
    "message": [
        "Congratulations you won a lottery",
        "Claim your free prize now",
        "Meeting at 5 pm today",
        "Let's have lunch tomorrow",
        "Win cash now",
        "Project submission deadline tomorrow",
        "Free entry in a weekly contest",
        "Important meeting update",
        "Limited time offer buy now",
        "Team discussion at office"
    ],
    "label": ["spam", "spam", "ham", "ham", "spam", "ham", "spam", "ham", "spam", "ham"]
}

df = pd.DataFrame(data)

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["message"])
y = df["label"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Model accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

st.success(f"Model Accuracy: {accuracy * 100:.2f}%")

# User input
user_input = st.text_area("Enter your email message:")

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter a message!")
    else:
        input_vector = vectorizer.transform([user_input])
        prediction = model.predict(input_vector)

        if prediction[0] == "spam":
            st.error("⚠ This is SPAM!")
        else:
            st.success("✅ This is NOT Spam")