# Heart Disease Prediction using Machine Learning

This project builds a machine learning model to predict the presence of heart disease using clinical patient data. The model is trained using a Random Forest classifier and evaluated using standard classification metrics.

---

## 📌 Project Overview

Heart disease is one of the leading causes of death worldwide. Early prediction using clinical parameters can help in timely diagnosis and treatment.

In this project:
- Clinical features are used to train a classification model
- A Random Forest algorithm is applied
- Performance is evaluated using accuracy, recall, precision, and confusion matrix

---

## 📂 Dataset

The dataset contains patient medical attributes such as:

- Age
- Sex
- Chest pain type
- Resting blood pressure
- Cholesterol level
- Fasting blood sugar
- ECG results
- Maximum heart rate
- Exercise induced angina
- Oldpeak (ST depression)
- Slope of ST segment
- Number of major vessels (ca)
- Thalassemia test result

**Target Variable**
- `0` → No heart disease
- `1` → Heart disease present

---

## ⚙️ Tech Stack

- Python
- Pandas
- Scikit-learn
- Jupyter Notebook

---

## 🧠 Model Used

- Random Forest Classifier
- Train-test split: 80/20
- Random state: 42

---

## 📊 Model Performance

Accuracy: **98.53%**  
Recall: **97.08%**  
Precision: **100%**

Confusion Matrix:
[[102 0]
[ 3 100]]


### Interpretation

- Model correctly identifies most patients with heart disease
- Very low false negatives
- High precision indicates reliable positive predictions
- Suitable for healthcare risk detection scenarios

---

## 🚀 Pipeline

1. Load dataset
2. Split features and target
3. Train Random Forest model
4. Evaluate using classification metrics
5. Generate predictions


### Interpretation

- High precision ensures reliable positive predictions
- Strong recall reduces the risk of missing actual heart disease cases
- Model demonstrates stable performance on unseen test data

---

## 🖥️ Streamlit Web Application

An interactive web interface allows users to input patient clinical details and receive instant predictions.

### App Features

- Real-time heart disease prediction
- Clinical input form
- Probability score output
- Risk classification:
  - High Risk
  - Low Risk

---

## ▶️ How to Run Locally
install dependencies

use: streamlit run app.py


Nikhil
Machine Learning Enthusiast

