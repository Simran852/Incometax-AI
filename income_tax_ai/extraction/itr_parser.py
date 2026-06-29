import pandas as pd
import re

def parse_itr(file):

    result = {}

    # -------------------
    # General Details
    # -------------------

    general = pd.read_excel(
        file,
        sheet_name="Part A- General Details"
    )

    result["pan"] = str(
        general.iloc[1,1]
    )

    # -------------------
    # Salary
    # -------------------

    salary = pd.read_excel(
        file,
        sheet_name="Salary"
    )

    result["salary"] = float(
        salary.iloc[4,1]
    )

    # -------------------
    # Other Sources
    # -------------------

    other = pd.read_excel(
        file,
        sheet_name="Other Sources"
    )

    result["interest"] = float(
        other.iloc[0,1]
    ) + float(
        other.iloc[1,1]
    )

    # -------------------
    # House Property
    # -------------------

    hp = pd.read_excel(
        file,
        sheet_name="House Property"
    )

    rent_text = str(
        hp.iloc[0,1]
    )

    rent_match = re.search(
        r'([0-9,]+)',
        rent_text
    )

    if rent_match:

        result["rent"] = float(
            rent_match.group(1)
            .replace(",","")
        )

    else:

        result["rent"] = 0

    # -------------------
    # TDS
    # -------------------

    tds = pd.read_excel(
        file,
        sheet_name="TDS and Bank details"
    )

    text = str(
        tds.columns[0]
    )

    tds_match = re.search(
        r'([0-9,]+)',
        text
    )

    if tds_match:

        result["tds"] = float(
            tds_match.group(1)
            .replace(",","")
        )

    else:

        result["tds"] = 0

    return result