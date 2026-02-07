# 📊 Student Score Prediction Using Linear Regression

![Python](https://img.shields.io/badge/Python-3.14-blue)
![ML](https://img.shields.io/badge/Machine%20Learning-Linear%20Regression-green)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

## 📌 Project Overview

This project predicts student academic performance (final scores) based on:

- Study Hours  
- Attendance Percentage  

A Linear Regression model is built using Python and Scikit-Learn after performing data cleaning, feature engineering, and Exploratory Data Analysis (EDA).

The objective is to understand how study habits and attendance affect student results and to build a predictive model with good accuracy.

---

## 🛠 Technologies Used

- Python 3.14.2  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  
- Scikit-Learn  

---

## 📂 Project Structure

student_score_prediction/
│
├── data.csv
├── main.py
├── README.md
└── LICENSE



---

## 📊 Dataset Description

| Column | Description |
|--------|-------------|
| StudyHours | Number of hours studied |
| Attendance | Attendance percentage |
| Score | Final student score |

---

## 🔍 Project Workflow

### 1️⃣ Data Cleaning

- Checked missing values  
- Validated dataset  

---

### 2️⃣ Exploratory Data Analysis (EDA)

Seaborn pairplot visualizes relationships between:

- StudyHours  
- Attendance  
- Score  

### 📈 Visualization Insights

- Strong positive correlation between StudyHours and Score  
- Strong positive correlation between Attendance and Score  
- Linear trends confirm suitability for regression  

---

### 3️⃣ Feature Engineering

Input:

- StudyHours  
- Attendance  

Target:

- Score  

---

### 4️⃣ Model Training

- 80/20 train-test split  
- Linear Regression model trained  

---

### 5️⃣ Model Evaluation

Accuracy measured using R² Score:

~85%


---

### 6️⃣ Result Interpretation

- Study hours have highest impact  
- Attendance positively influences performance  

Study time is identified as the main academic performance driver.

---

## ▶ How To Run

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn

python main.py
```
🧪 Prediction Example

Example input:
StudyHours = 8  
Attendance = 90

Predicted Score:
~78–82

✅ Key Learnings

Linear Regression implementation

Exploratory Data Analysis

Feature engineering

Model evaluation

Interpretation of regression coefficients

🚀 Future Enhancements

User input prediction

Save trained model

Streamlit web interface

Deployment

✨ Author

Amar Pal
Computer Science Undergraduate
Aspiring Full Stack & AI Developer



---

# 🥈 2. LICENSE File (MIT)

Create a file:


Paste:

```txt
MIT License

Copyright (c) 2026 Amar Pal

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...

```
## 📸 Project Output

![EDA](screenshots/eda.png)
