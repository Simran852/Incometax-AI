import pandas as pd


def parse_ais(file):

    result = {}

    excel = pd.ExcelFile(file)

    # ---------------------------------
    # SUMMARY
    # ---------------------------------

    summary = pd.read_excel(
        file,
        sheet_name="Summary"
    )

    result["pan"] = str(
        summary.iloc[0]["PAN"]
    )

    result["name"] = str(
        summary.iloc[0]["Name"]
    )

    result["ay"] = str(
        summary.iloc[0]["AY"]
    )

    result["fy"] = str(
        summary.iloc[0]["FY"]
    )

    # ---------------------------------
    # TDS SUMMARY
    # ---------------------------------

    try:

        tds_sheet = pd.read_excel(
            file,
            sheet_name="Part A - TDS Summary"
        )

        result["ais_tds"] = float(

            tds_sheet
            .select_dtypes(
                include="number"
            )
            .sum()
            .sum()
        )

    except Exception:

        result["ais_tds"] = 0.0

    # ---------------------------------
    # PROPERTY TRANSACTIONS
    # ---------------------------------

    try:

        property_sheet = pd.read_excel(
            file,
            sheet_name="Part A2 Property"
        )

        property_amount = (

            property_sheet
            .select_dtypes(
                include="number"
            )
            .sum()
            .sum()
        )

        result[
            "property_value"
        ] = float(property_amount)

    except Exception:

        result[
            "property_value"
        ] = 0.0

    # ---------------------------------
    # HIGH VALUE TRANSACTIONS (SFT)
    # ---------------------------------

    try:

        sft_sheet = pd.read_excel(
            file,
            sheet_name="Part E SFT"
        )

        high_value_amount = (

            sft_sheet
            .select_dtypes(
                include="number"
            )
            .sum()
            .sum()
        )

        result[
            "high_value_transaction"
        ] = float(
            high_value_amount
        )

    except Exception:

        result[
            "high_value_transaction"
        ] = 0.0

    return result