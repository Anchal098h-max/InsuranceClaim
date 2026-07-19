# 🏥 Insurance Claim Prediction using CatBoost

A Machine Learning web application that predicts whether a customer is likely to make an insurance claim based on personal and insurance-related information.

The project is built using **CatBoost Classifier** and deployed with **Flask**.

---

# 📌 Features

- Predict Insurance Claim
- CatBoost Classifier
- Feature Engineering
- Hyperparameter Tuning using Optuna
- Flask Web Application
- Bootstrap User Interface
- Prediction Probability
- Responsive Design

---

# 📂 Project Structure

```
InsuranceClaim/
│
├── app.py
├── model.pkl
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

# 📊 Dataset Features

| Feature | Description |
|----------|-------------|
| Age | Customer Age |
| Sex | Male/Female |
| BMI | Body Mass Index |
| Children | Number of Children |
| Smoker | Smoking Status |
| Region | Residential Region |
| Charges | Medical Charges |

---

# ⚙️ Feature Engineering

The following engineered features were used:

```python
bmi_smoker = bmi * smoker
bmi_age = bmi * age
```

---

# 🤖 Machine Learning Model

Algorithm Used:

- CatBoost Classifier

Why CatBoost?

- Handles categorical features efficiently
- High accuracy
- Less preprocessing required
- Robust against overfitting
- Excellent performance on tabular datasets

---

# 🔍 Hyperparameter Tuning

Hyperparameter optimization was performed using **Optuna**.

Optimized Parameters:

- iterations
- learning_rate
- depth
- l2_leaf_reg
- border_count
- random_strength

Cross Validation:

- Stratified K-Fold
- 5 Folds

Evaluation Metric:

- F1 Score

---

# 📈 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | **98%+** |
| F1 Score | **97%+** |

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- CatBoost
- Optuna
- Flask
- Bootstrap 5
- Joblib

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/InsuranceClaimPrediction.git
```

Go inside the project

```bash
cd InsuranceClaim
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5001
```

---

# 📥 User Inputs

- Age
- Gender
- BMI
- Children
- Smoker
- Region
- Charges

---

# 📤 Output

The application predicts:

- Insurance Claim
- No Insurance Claim

Along with prediction probability.

---

# 📸 Screenshots

## Home Page

![alt text](image-2.png)
![alt text](image-3.png)

---

## Prediction Result

![alt text](image.png)
![alt text](image-1.png)

---

# 📌 Future Improvements

- Docker Deployment
- Cloud Deployment (Render / Railway / AWS)
- REST API
- Authentication
- Database Integration
- Explainable AI using SHAP

---

# 👨‍💻 Author

**Anchal kumar**

GitHub:
https://github.com/yourusername

LinkedIn:
https://linkedin.com/in/yourprofile

---

# ⭐ If you like this project, please give it a star!