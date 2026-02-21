# 📧 AI-Based Spam Email Classifier

An AI-powered Spam Email Classification system built using **Machine Learning and Natural Language Processing (NLP)**.  
The application classifies email messages as **Spam** or **Not Spam (Ham)** and provides real-time predictions through a Streamlit web interface.

---

## 📌 Project Overview

Spam emails are increasing rapidly and often contain phishing links, malicious attachments, and unwanted advertisements. Manual filtering is inefficient and prone to errors.  

This project demonstrates how Machine Learning can be used to automatically classify email messages and reduce spam exposure.

The system follows a complete ML workflow:
- Text preprocessing
- Feature extraction
- Model training
- Model evaluation
- Web-based deployment

---

## 🎯 Problem Statement

Unwanted spam emails:
- Waste time and reduce productivity
- Contain phishing or malicious content
- Increase cybersecurity risks

An intelligent automated solution is required to accurately detect and filter spam emails.

---

## 🚀 Proposed Solution

This project implements a Machine Learning-based spam detection system that:

- Accepts user email input
- Converts text into numerical features
- Applies a trained classification model
- Instantly predicts Spam or Not Spam
- Displays results via an interactive web interface

---

## 🧠 Machine Learning Approach

### 1️⃣ Text Preprocessing
Email messages are transformed into numerical data using:
- **CountVectorizer (Bag-of-Words model)**

This converts text into feature vectors based on word frequency.

### 2️⃣ Data Splitting
The dataset is divided into:
- 70% Training Data
- 30% Testing Data

### 3️⃣ Algorithm Used
**Multinomial Naive Bayes**

Why Naive Bayes?
- Highly effective for text classification
- Fast training and prediction
- Performs well even with small datasets
- Computationally efficient

### 4️⃣ Model Evaluation
- Accuracy Score is calculated
- Performance displayed in the Streamlit interface

---

## 🛠 Technologies Used

- Python
- Pandas
- Scikit-learn
- CountVectorizer (NLP)
- Multinomial Naive Bayes
- Streamlit
- Visual Studio Code

---

## 🏗 System Architecture

User Input  
⬇  
Text Preprocessing  
⬇  
Feature Extraction (CountVectorizer)  
⬇  
Naive Bayes Classification  
⬇  
Spam / Not Spam Prediction  

---

## ▶ How to Run the Project

### Step 1: Install Dependencies

```bash
py -m pip install pandas scikit-learn streamlit
```

### Step 2: Run the Application

```bash
py -m streamlit run app.py
```

### Step 3: Open in Browser

Visit:

```
http://localhost:8501
```

---

## 📊 Output

- User enters email message
- Model predicts:
  - ⚠ Spam
  - ✅ Not Spam
- Displays model accuracy
- Provides real-time interaction

---

## 🔮 Future Enhancements

- Use large real-world datasets
- Implement Deep Learning models (LSTM, BERT)
- Add confusion matrix visualization
- Improve text preprocessing techniques
- Deploy on AWS / Azure / GCP
- Integrate with real email platforms

---

## 💡 Key Learning Outcomes

- Understanding of NLP fundamentals
- Implementation of ML classification models
- Model training and evaluation techniques
- Real-time web app deployment using Streamlit
- End-to-end Machine Learning project development

---

## 📂 Project Structure

```
spam_project/
│── app.py
│── README.md
```

---

## 👩‍💻 Author

Sindhuja Srinivasu  
AI & Machine Learning Internship Project  
