# Import required libraries
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
import uvicorn


# Create the FastAPI application
app = FastAPI(
    title="Student Academic Risk Intelligence System API",
    description="API for analyzing student performance data",
    version="1.0.0"
)


# Function to load and prepare the student dataset
def load_data():
    # Load Maths.csv from the data folder
    df = pd.read_csv("data/Maths.csv")

    # Create Result based on the final grade (G3)
    # G3 = 0  -> Dropout
    # G3 = 1-9 -> Fail
    # G3 = 10-20 -> Pass
    df["Result"] = df["G3"].apply(
        lambda x: "Dropout" if x == 0 else ("Fail" if x <= 9 else "Pass")
    )

    # Calculate percentage from G3
    df["Percentage"] = (df["G3"] / 20) * 100

    # Calculate average alcohol consumption
    df["avg_alcohol"] = (df["Dalc"] + df["Walc"]) / 2

    # Calculate average education level of the parents
    df["parent_edu_avg"] = (df["Medu"] + df["Fedu"]) / 2

    # Calculate the grade trend from G1 to G3
    df["grade_trend"] = df["G3"] - df["G1"]

    # Count "yes" values across school support, family support,
    # and paid classes
    support_columns = ["schoolsup", "famsup", "paid"]
    df["total_support"] = (
        df[support_columns]
        .apply(lambda row: (row == "yes").sum(), axis=1)
    )

    # Calculate the academic risk score
    df["risk_score"] = (
        (df["failures"] * 2)
        + (df["absences"] / 10)
        + df["avg_alcohol"]
        - df["studytime"]
    )

    # Calculate the average of G1 and G2
    df["g1_g2_avg"] = (df["G1"] + df["G2"]) / 2

    # Return the prepared DataFrame
    return df


# Load and prepare the dataset when the application starts
df = load_data()


# Endpoint 1: Get overall student academic summary
@app.get("/summary")
def get_summary():
    # Exclude dropout students (G3 = 0) for average and pass rate
    non_dropout = df[df["G3"] != 0]

    # Calculate total number of students
    total_students = len(df)

    # Calculate average G3 for non-dropout students
    class_average_g3 = np.mean(non_dropout["G3"])

    # Calculate pass rate among non-dropout students only
    pass_rate_percent = (
        np.sum(non_dropout["G3"] >= 10) / len(non_dropout)
    ) * 100

    # Count at-risk students (G3 from 1 to 9)
    at_risk_count = np.sum(
        (df["G3"] >= 1) & (df["G3"] <= 9)
    )

    # Count dropout students (G3 = 0)
    dropout_count = np.sum(df["G3"] == 0)

    # Return the summary as JSON
    return {
        "total_students": int(total_students),
        "class_average_g3": round(float(class_average_g3), 2),
        "pass_rate_percent": round(float(pass_rate_percent), 2),
        "at_risk_count": int(at_risk_count),
        "dropout_count": int(dropout_count)
    }


# Endpoint 2: Get students who are academically at risk
@app.get("/at-risk")
def get_at_risk():
    # Filter students whose G3 is between 1 and 9
    at_risk = df[
        (df["G3"] >= 1) & (df["G3"] <= 9)
    ].copy()

    # Sort by G3 in ascending order (worst-performing students first)
    at_risk = at_risk.sort_values("G3", ascending=True)

    # Create the required response list
    result = []

    for index, row in at_risk.iterrows():
        result.append({
            "student_index": int(index),
            "G1": int(row["G1"]),
            "G2": int(row["G2"]),
            "G3": int(row["G3"]),
            "absences": int(row["absences"])
        })

    # Return the list of at-risk students
    return result


# Endpoint 3: Get the top 5 students
@app.get("/top-students")
def get_top_students():
    # Exclude dropout students (G3 = 0)
    non_dropout = df[df["G3"] != 0].copy()

    # Sort students by G3 in descending order
    # and select the top 5 students
    top_students = non_dropout.sort_values(
        "G3", ascending=False
    ).head(5)

    # Create the required response list
    result = []

    for index, row in top_students.iterrows():
        result.append({
            "student_index": int(index),
            "G1": int(row["G1"]),
            "G2": int(row["G2"]),
            "G3": int(row["G3"])
        })

    # Return the top 5 students
    return result


# Root endpoint: Provides basic API information
@app.get("/")
def root():
    return {
        "message": "Student Academic Risk Intelligence System API",
        "docs": "Visit /docs for full API documentation",
        "version": "1.0.0"
    }


# Main block: Starts the FastAPI server
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )