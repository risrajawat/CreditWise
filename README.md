# 🏦 CreditWise - Loan Approval Prediction System

CreditWise is a beginner-friendly Machine Learning project that predicts whether a loan application is likely to be approved based on applicant information. This project was built as part of my Machine Learning learning journey to understand the complete ML workflow—from data preprocessing and exploratory data analysis (EDA) to model training, evaluation, and basic deployment using Streamlit.

---

## 🚀 Project Overview

The primary objective of this project is to predict loan approval status using Machine Learning algorithms and compare different classification models to identify the best-performing model.

The project includes:

* Data Cleaning & Preprocessing
* Exploratory Data Analysis (EDA)
* Feature Engineering
* Model Training
* Model Evaluation
* Model Persistence using Joblib
* Basic Streamlit Web Interface

---

## 📂 Dataset Features

The dataset contains applicant-related information such as:

* Applicant Income
* Co-applicant Income
* Age
* Dependents
* Existing Loans
* Savings
* Collateral Value
* Loan Amount
* Loan Term
* Education Level
* Employment Status
* Employer Category
* Property Area
* Credit Score
* Debt-to-Income Ratio (DTI)
* Loan Purpose
* Gender

Target Variable:

* **Loan_Status**

  * Approved
  * Rejected

---

## 📊 Exploratory Data Analysis (EDA)

Performed several exploratory data analysis techniques, including:

* Dataset Overview
* Missing Value Analysis
* Distribution Plots
* Correlation Analysis
* Outlier Detection
* Feature Relationship Analysis

---

## ⚙️ Data Preprocessing

The preprocessing pipeline includes:

* Handling Missing Values
* Encoding Categorical Features
* Feature Engineering
* Standard Scaling
* Train-Test Split

---

## 🧠 Machine Learning Models Used

The following models were trained and compared:

* Logistic Regression
* K-Nearest Neighbors (KNN)
* Gaussian Naive Bayes

---

## 📈 Model Evaluation

Models were evaluated using:

* Accuracy Score
* Precision Score
* Recall Score
* F1 Score
* Confusion Matrix

Since the project focuses on minimizing incorrect loan approvals, **Precision** was considered an important evaluation metric while selecting the final model.

After comparing all models, **Gaussian Naive Bayes** provided the best performance for this project's objective and was selected as the final model.

---

## 💾 Model Saving

The trained model and preprocessing objects were saved using Joblib for future deployment.

Saved files include:

* `loan_model.pkl`
* `scaler.pkl`
* `encoder.pkl`

---

## 🌐 Streamlit Prototype

A basic Streamlit interface was created to understand how Machine Learning models can be integrated with a web application.

Current functionality:

* Basic user interface
* Model loading
* Input forms
* Deployment experimentation

The deployment pipeline will be improved in future versions using **Scikit-learn Pipelines** for cleaner preprocessing and prediction.

---

## 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Joblib
* Streamlit
* Jupyter Notebook

---

## 📁 Project Structure

```text
CreditWise/
│
├── credit_wise.ipynb
├── loan_approval_data.csv
├── app.py
├── models/
│   ├── loan_model.pkl
│   ├── scaler.pkl
│   └── encoder.pkl
├── requirements.txt
└── README.md
```

---

## 🎯 Future Improvements

Planned improvements include:

* Scikit-learn Pipeline
* ColumnTransformer
* Better Feature Engineering
* Hyperparameter Tuning
* Improved Streamlit UI
* Model Confidence Scores
* Cloud Deployment
* Better Error Handling

---

## 📚 Learning Outcomes

Through this project, I learned:

* End-to-End Machine Learning Workflow
* Data Cleaning & Preprocessing
* Feature Engineering
* Classification Algorithms
* Model Evaluation
* Saving ML Models with Joblib
* Introduction to Streamlit
* Basic Machine Learning Deployment Concepts

---

## 👨‍💻 Author

**Rishabh Singh**
