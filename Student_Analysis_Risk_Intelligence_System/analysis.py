import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px


# ---------------------------------------------------------
# Load and Prepare Data
# ---------------------------------------------------------

def load_and_prepare_data(filepath):

    # Load the CSV file
    df = pd.read_csv(filepath)

    # Create Result based on G3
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

    # Calculate average parent education
    df["parent_edu_avg"] = (df["Medu"] + df["Fedu"]) / 2

    # Calculate grade trend from G1 to G3
    df["grade_trend"] = df["G3"] - df["G1"]

    # Count "yes" values in support-related columns
    support_columns = ["schoolsup", "famsup", "paid"]

    df["total_support"] = (
        df[support_columns]
        .apply(lambda row: (row == "yes").sum(), axis=1)
    )

    # Calculate academic risk score
    df["risk_score"] = (
        (df["failures"] * 2)
        + (df["absences"] / 10)
        + df["avg_alcohol"]
        - df["studytime"]
    )

    # Calculate average of G1 and G2
    df["g1_g2_avg"] = (df["G1"] + df["G2"]) / 2

    # Return the prepared DataFrame
    return df


# ---------------------------------------------------------
# Calculate Statistics
# ---------------------------------------------------------

def calculate_statistics(df):

    # Exclude dropouts from academic performance calculations
    non_dropout = df[df["G3"] != 0]

    # Calculate average G3 of non-dropout students
    class_avg_g3 = np.mean(non_dropout["G3"])

    # Calculate pass rate among non-dropout students only
    pass_rate = (
        np.sum(non_dropout["G3"] >= 10) / len(non_dropout)
    ) * 100

    # Count dropout students
    dropout_count = np.sum(df["G3"] == 0)

    # Count at-risk students (G3 from 1 to 9)
    at_risk_count = np.sum(
        (df["G3"] >= 1) & (df["G3"] <= 9)
    )

    # Calculate correlation matrix for G1, G2 and G3
    # Dropout students are excluded
    correlation_matrix = np.corrcoef(
        non_dropout[["G1", "G2", "G3"]].values.T
    )

    # Return statistics as a dictionary
    return {
        "class_avg_g3": class_avg_g3,
        "pass_rate": pass_rate,
        "dropout_count": dropout_count,
        "at_risk_count": at_risk_count,
        "correlation_matrix": correlation_matrix
    }


# ---------------------------------------------------------
# Generate Static Charts
# ---------------------------------------------------------

def generate_static_charts(df):

    import os

    # Create output folder if it does not exist
    os.makedirs("output", exist_ok=True)

    # ---------------------------------------------------------
    # Chart 1: Average G3 by Study Time
    # ---------------------------------------------------------

    # Calculate average G3 for each studytime level
    avg_g3 = df.groupby("studytime")["G3"].mean()

    # Create bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(avg_g3.index, avg_g3.values)

    # Add title and axis labels
    plt.title("Average G3 by Study Time")
    plt.xlabel(
        "Study Time (1=<2hrs, 2=2-5hrs, 3=5-10hrs, 4=>10hrs)"
    )
    plt.ylabel("Average G3")

    # Set X-axis studytime levels
    plt.xticks([1, 2, 3, 4])

    # Adjust layout
    plt.tight_layout()

    # Save chart
    plt.savefig("output/avg_g3_by_studytime.png")

    # Close chart
    plt.close()

    # ---------------------------------------------------------
    # Chart 2: Student Result Distribution
    # ---------------------------------------------------------

    # Count students in each result category
    result_counts = df["Result"].value_counts()

    # Keep the required order
    result_counts = result_counts.reindex(
        ["Pass", "Fail", "Dropout"],
        fill_value=0
    )

    # Create pie chart
    plt.figure(figsize=(7, 7))

    plt.pie(
        result_counts.values,
        labels=result_counts.index,
        autopct="%1.1f%%"
    )

    # Add title
    plt.title("Student Result Distribution")

    # Adjust layout
    plt.tight_layout()

    # Save pie chart
    plt.savefig("output/pass_fail_dropout_pie.png")

    # Close chart
    plt.close()


# ---------------------------------------------------------
# Generate Interactive Charts
# ---------------------------------------------------------

def generate_interactive_charts(df):

    # ---------------------------------------------------------
    # Chart 1: Study Time vs Final Grade
    # ---------------------------------------------------------

    # Create scatter plot
    fig1 = px.scatter(
        df,
        x="studytime",
        y="G3",
        color="Result",
        hover_data=["absences", "G1", "G2"],
        title="Study Time vs Final Grade (G3)",
        color_discrete_map={
            "Pass": "green",
            "Fail": "red",
            "Dropout": "grey"
        }
    )

    # Display interactive scatter plot
    fig1.show()

    # ---------------------------------------------------------
    # Chart 2: Average G3 by Internet Access
    # ---------------------------------------------------------

    # Calculate average G3 for each internet group
    avg_g3_internet = (
        df.groupby("internet", as_index=False)["G3"]
        .mean()
    )

    # Create bar chart
    fig2 = px.bar(
        avg_g3_internet,
        x="internet",
        y="G3",
        color="internet",
        title="Average G3 by Internet Access"
    )

    # Display interactive bar chart
    fig2.show()


# ---------------------------------------------------------
# Print Analysis Summary
# ---------------------------------------------------------

def print_summary(stats):

    # Print summary heading
    print("=" * 48)
    print("STUDENT ACADEMIC RISK INTELLIGENCE SYSTEM")
    print()
    print("ANALYSIS SUMMARY")
    print("=" * 48)

    # Calculate total students
    total_students = (
        stats["dropout_count"]
        + stats["at_risk_count"]
    )

    # Print statistics
    print(f"Total Students        : {total_students}")
    print(f"Class Average G3      : {stats['class_avg_g3']:.2f}")
    print(f"Pass Rate             : {stats['pass_rate']:.2f}%")
    print(f"At-Risk Count         : {stats['at_risk_count']}")
    print(f"Dropout Count         : {stats['dropout_count']}")

    # Print closing line
    print("=" * 48)


# ---------------------------------------------------------
# Main Block
# ---------------------------------------------------------

if __name__ == "__main__":

    # Load and prepare dataset
    df = load_and_prepare_data("data/Maths.csv")

    # Calculate statistics
    stats = calculate_statistics(df)

    # Generate static charts
    generate_static_charts(df)

    # Generate interactive charts
    generate_interactive_charts(df)

    # Print summary
    print_summary(stats)

    # Display completion message
    print("Analysis complete. Charts saved to output/ folder")