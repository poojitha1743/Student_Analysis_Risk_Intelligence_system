def load_and_prepare_data(filepath):
    import pandas as pd

    # Step 1: Load the CSV file into a DataFrame
    df = pd.read_csv(filepath)

    # Step 2: Create Result based on the final grade (G3)
    # G3 = 0  -> Dropout
    # G3 = 1-9 -> Fail
    # G3 = 10-20 -> Pass
    df["Result"] = df["G3"].apply(
        lambda x: "Dropout" if x == 0 else ("Fail" if x <= 9 else "Pass")
    )

    # Step 3: Convert G3 into percentage
    df["Percentage"] = (df["G3"] / 20) * 100

    # Step 4: Calculate average alcohol consumption
    df["avg_alcohol"] = (df["Dalc"] + df["Walc"]) / 2

    # Step 5: Calculate average education level of parents
    df["parent_edu_avg"] = (df["Medu"] + df["Fedu"]) / 2

    # Step 6: Calculate the grade trend from G1 to G3
    df["grade_trend"] = df["G3"] - df["G1"]

    # Step 7: Count the number of "yes" values in support-related columns
    support_columns = ["schoolsup", "famsup", "paid"]
    df["total_support"] = (
        df[support_columns]
        .apply(lambda row: (row == "yes").sum(), axis=1)
    )

    # Step 8: Calculate the academic risk score
    df["risk_score"] = (
        (df["failures"] * 2)
        + (df["absences"] / 10)
        + df["avg_alcohol"]
        - df["studytime"]
    )

    # Step 9: Calculate the average of first and second period grades
    df["g1_g2_avg"] = (df["G1"] + df["G2"]) / 2

    # Step 10: Return the complete prepared DataFrame
    return df