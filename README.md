# 👨‍💼 Employee Performance Predictor using Data Analytics

## 🚀 Project Overview

This project is a Machine Learning-based system designed to predict employee performance using data analytics techniques. It simulates a real-world HR analytics environment where employee attributes are analyzed to classify them as **High Performer** or **Low Performer**.

The system uses a synthetic HR dataset and applies a **Random Forest Classifier** to learn patterns and make predictions. An interactive **Streamlit web application** is built to demonstrate real-time predictions.

---

## 🎯 Problem Statement

Organizations struggle to identify employee performance trends manually. This project aims to automate performance evaluation using data-driven machine learning techniques to support:

- Employee evaluation
- Promotion decisions
- Training requirement analysis
- Workforce optimization

---

## 💡 Key Features

- Synthetic HR dataset generation
- Data preprocessing and feature engineering
- Exploratory Data Analysis (EDA)
- Machine Learning model training
- Performance prediction (High/Low performer)
- Interactive Streamlit web application
- Feature importance visualization

---

## 🛠️ Tech Stack

### 🔹 Programming Language
- Python 🐍 → Core language for data science and ML pipeline

### 🔹 Data Handling
- Pandas → Data manipulation and analysis  
- NumPy → Numerical computations  

### 🔹 Machine Learning
- Scikit-learn → Model building and evaluation  
- Random Forest Classifier → Prediction model  

### 🔹 Visualization
- Matplotlib → Graph plotting  
- Seaborn → Statistical visualizations  

### 🔹 Deployment
- Streamlit → Interactive web application  
- Joblib → Model saving and loading  

---

## 🧠 Machine Learning Workflow


Data Generation → Data Preprocessing → Feature Engineering → Model Training → Evaluation → Prediction → Visualization


---

## 📁 Project Structure


Employee-Performance-Predictor/
│
├── data/
│ └── employee_data.csv
│
├── src/
│ ├── data_generation.py
│ ├── preprocess.py
│ ├── model.py
│ ├── evaluate.py
│ └── visualize.py
│
├── models/
│ └── model.pkl
│
├── images/
│
├── app.py
├── main.py
├── requirements.txt
└── README.md


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/employee-performance-predictor-ml.git
cd employee-performance-predictor-ml
2️⃣ Create virtual environment
python -m venv venv
Activate environment
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate
3️⃣ Install dependencies
pip install -r requirements.txt
🚀 How to Run the Project
Step 1: Train the model
python main.py
Step 2: Run Streamlit app
streamlit run app.py
📊 Model Output

The system predicts:

🟢 High Performer Employee
🔴 Low Performer Employee

It also provides probability scores and feature-based insights.

📈 Key Insights
Experience and training hours strongly influence performance
Employee satisfaction plays a critical role
Random Forest provides high accuracy for classification tasks
📷 Screenshots (Add in GitHub)
Dataset preview
Streamlit UI
Prediction results
Feature importance graph
🙏 Acknowledgements

Special thanks to my mentor for continuous guidance and support throughout this project development journey.

📌 Future Improvements
Integration with real HR datasets
Employee attrition prediction
Advanced ML models (XGBoost, Deep Learning)
Cloud deployment (AWS / Streamlit Cloud)
Role-based HR dashboard