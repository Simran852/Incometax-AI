import pandas as pd

def parse_form16(file):

    df = pd.read_excel(file)

    # Debug
    print(df.head())

    salary_col = pd.to_numeric(
        df["Amount Paid/Credited (₹)"],
        errors="coerce"
    )

    tds_col = pd.to_numeric(
        df["Tax Deducted (₹)"],
        errors="coerce"
    )

    total_salary = salary_col.fillna(0).sum()

    total_tds = tds_col.fillna(0).sum()

    return {

        "salary": float(total_salary),

        "tds": float(total_tds)

    }