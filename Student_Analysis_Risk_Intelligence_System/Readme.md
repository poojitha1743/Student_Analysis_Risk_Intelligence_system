# 🎓 Student Academic Risk Intelligence System

A Python-based project that analyzes student Mathematics performance and identifies students who are failing. It provides an interactive Streamlit dashboard and a FastAPI backend to view student performance and academic details.

## ✨ Features

- 📊 Displays total students, class average, pass rate and at-risk students.
- 📈 Shows charts for study time, internet access and final grades.
- 🔍 Filters students based on Pass, Fail and Dropout results.
- ⚠️ Lists students who are at academic risk.
- 🏆 Displays the top 5 performing students.
- 🚀 Provides REST API endpoints to access student data.

## 🛠️ Technologies Used

- 🐍 Python
- 🐼 Pandas
- 🔢 NumPy
- 📉 Matplotlib
- 📊 Plotly
- 🎨 Streamlit
- ⚡ FastAPI

## 📂 Dataset

The project uses `Maths.csv`, which contains 397 student records.

- G1 – First-period grade
- G2 – Second-period grade
- G3 – Final grade (0 to 20)

### 📋 Student Results

| Result | Final Grade | Students |
|---|---|---:|
| 🟢 Pass | 10–20 | 265 |
| 🟡 Fail | 1–9 | 93 |
| 🔴 Dropout | 0 | 39 |

- 📌 Class Average (excluding dropouts): 11.51
- 📈 Pass Rate (excluding dropouts): 74.02%

## ⚙️ How to Run

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/poojitha1743/Student_Analysis_Risk_Intelligence_system.git
```

### 2️⃣ Install Dependencies

```bash
pip install -r Student_Analysis_Risk_Intelligence_System/requirements.txt
```

### 3️⃣ Run Streamlit Dashboard

```bash
streamlit run Student_Analysis_Risk_Intelligence_System/app.py
```

### 4️⃣ Run FastAPI Backend

```bash
cd Student_Analysis_Risk_Intelligence_System
uvicorn main:app --reload
```

### 5️⃣ Run Analysis

```bash
python analysis.py
```

## 🌐 API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Basic API information |
| `/summary` | Student performance summary |
| `/at-risk` | List of at-risk students |
| `/top-students` | Top 5 students |

📖 **API Documentation:** http://127.0.0.1:8000/docs

## 🎯 Project Goal

To analyze student performance, identify students who need academic support, and present useful insights through data visualization and REST APIs.

## 🌟 Project Credits

💡 Designed and developed by **Sai Veera Poojitha Palla**

🔗 [Connect on GitHub](https://github.com/poojitha1743)

---

