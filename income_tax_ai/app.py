import streamlit as st
import traceback

from utils.din_generator import generate_din
from utils.dsc import apply_dsc
from utils.pdf_generator import create_notice_pdf
from extraction.ais_parser import parse_ais
from extraction.form16_parser import parse_form16
from extraction.itr_parser import parse_itr
from extraction.docx_parser import parse_docx

from rules.salary_rule import validate_salary
from rules.tds_rule import validate_tds
from rules.interest_rule import validate_interest
from rules.rent_rule import validate_rent
from rules.risk_engine import calculate_risk
from rules.ai_summary import generate_summary
from rules.investigation_report import build_investigation_report
from rules.rent_rule import validate_rent


from llm.recommendation import generate_recommendation
from llm.notice_generator import generate_notice
from llm.notice_refiner import refine_notice

from rules.property_rule import (
    validate_property_transaction
)

from rules.high_value_transaction_rule import (
    validate_high_value_transaction
)

from rules.fraud_detector import (
    detect_fraud
)

# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------

st.set_page_config(
    page_title="AI Income Tax Officer Assistant",
    layout="wide"
)

st.title("AI Income Tax Officer Assistant")

st.markdown(
    """
Upload the following documents:

- AIS
- ITR
- Form16
- Notice u/s 133(6)

The system will:

- Extract taxpayer information
- Compare declared income
- Detect mismatches
- Calculate risk score
- Generate AI recommendation
"""
)

# ----------------------------------------------------
# FILE UPLOADS
# ----------------------------------------------------

ais_file = st.file_uploader(
    "Upload AIS",
    type=["xlsx"]
)

itr_file = st.file_uploader(
    "Upload ITR",
    type=["xlsx"]
)

form16_file = st.file_uploader(
    "Upload Form16",
    type=["xlsx"]
)

notice_file = st.file_uploader(
    "Upload Notice",
    type=["docx"]
)

# ----------------------------------------------------
# ANALYZE BUTTON
# ----------------------------------------------------

if "analysis_done" not in st.session_state:
    st.session_state["analysis_done"] = False

if st.button("Analyze"):

    st.session_state["analysis_done"] = True

if st.session_state["analysis_done"]:

    findings = []

    try:

        # ------------------------------------------------
        # VALIDATIONS
        # ------------------------------------------------

        if ais_file is None:
            st.error("Please upload AIS")
            st.stop()

        if itr_file is None:
            st.error("Please upload ITR")
            st.stop()

        if form16_file is None:
            st.error("Please upload Form16")
            st.stop()

        # ------------------------------------------------
        # PARSE DOCUMENTS
        # ------------------------------------------------

        ais = parse_ais(
            ais_file
        )

        # ---------------------------------------------
        # AIS EXTRACTED DATA (TEMPORARY DEBUG)
        # ---------------------------------------------

      
        itr = parse_itr(
            itr_file
        )

        form16 = parse_form16(form16_file)

        notice_text = ""

        if notice_file:

            notice_text = parse_docx(
                notice_file
            )

        # ------------------------------------------------
        # TAXPAYER PROFILE
        # ------------------------------------------------

        st.subheader("Taxpayer Profile")

        profile = {

            "PAN":
                ais.get(
                    "pan",
                    "N/A"
                ),

            "Name":
                ais.get(
                    "name",
                    "N/A"
                ),

            "Assessment Year":
                ais.get(
                    "ay",
                    "N/A"
                ),

            "Financial Year":
                ais.get(
                    "fy",
                    "N/A"
                )
        }

        st.json(profile)

        # ------------------------------------------------
        # PARSED DATA
        # ------------------------------------------------

        st.subheader(
            "Extracted Data"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.write("### AIS")

            st.json(ais)

        with col2:

            st.write("### ITR")

            st.json(itr)

        with col3:

            st.write("### FORM16")

            st.json(form16)

        # ------------------------------------------------
        # VALUES FOR RULE ENGINE
        # ------------------------------------------------

        salary_itr = float(
            itr.get(
                "salary",
                0
            )
        )

        salary_form16 = float(
            form16.get(
                "salary",
                0
            )
        )

        itr_tds = float(
            itr.get(
                "tds",
                0
            )
        )

        ais_tds = float(
            ais.get(
                "ais_tds",
                0
            )
        )

        itr_interest = float(
            itr.get(
                "interest",
                0
            )
        )

        # Currently AIS interest extraction
        # not implemented

        ais_interest = itr_interest

        rent_claimed = float(
            itr.get(
                "rent",
                0
            )
        )

        # Notice parser comparison
        # will be implemented later

        rent_verified = rent_claimed

        # ---------------------------------------------
        # PROPERTY TRANSACTION
        # ---------------------------------------------

        property_value = float(

            ais.get(
                "property_value",
                0
            )
        )

        declared_income = salary_itr

        # ---------------------------------------------
        # HIGH VALUE TRANSACTION
        # ---------------------------------------------

        high_value_transaction = float(

            ais.get(
                "high_value_transaction",
                0
            )
        )

        # ------------------------------------------------
        # RULE ENGINE
        # ------------------------------------------------

        findings.append(

            validate_salary(
                salary_itr,
                salary_form16
            )
        )

        findings.append(

            validate_tds(
                itr_tds,
                ais_tds
            )
        )

        findings.append(

            validate_interest(
                itr_interest,
                ais_interest
            )
        )

        findings.append(

            validate_rent(
                rent_claimed,
                rent_verified
            )
        )

        findings.append(

            validate_property_transaction(

                property_value,

                declared_income
            )
        )

        findings.append(

            validate_high_value_transaction(

                high_value_transaction,

                declared_income
            )
        )


        # ------------------------------------------------
        # RISK ENGINE
        # ------------------------------------------------

        # ---------------------------------------------
        # RULE RESULTS (TEMPORARY DEBUG)
        # ---------------------------------------------


        risk = calculate_risk(
            findings
        )

        investigation_report = build_investigation_report(
            findings
        )

        # ---------------------------------------------
        # RISK ASSESSMENT
        # ---------------------------------------------

        st.subheader(
            "Risk Assessment"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Risk Score",
                risk["risk_score"]
            )

        with col2:

            st.metric(
                "Risk Level",
                risk["risk_level"]
            )

        st.progress(
            min(
                risk["risk_score"] / 100,
                1.0
            )
        )

        # ---------------------------------------------
        # TAX INVESTIGATION REPORT
        # ---------------------------------------------

        st.subheader(
            "Tax Investigation Report"
        )

        approved_issues = []

        for issue in investigation_report:

            st.markdown(
                f"### Issue #{issue['issue_id']}"
            )

            st.write(
                f"Type: {issue['issue_name']}"
            )

            st.write(
                f"Description: {issue['description']}"
            )

            st.write(
                f"Risk: {issue['risk']}"
            )

            col1, col2 = st.columns(2)

            with col1:

                accept = st.checkbox(
                    f"Accept Issue {issue['issue_id']}",
                    key=f"accept_{issue['issue_id']}"
                )

            with col2:

                reject = st.checkbox(
                    f"Reject Issue {issue['issue_id']}",
                    key=f"reject_{issue['issue_id']}"
                )

            edited_text = st.text_area(
                f"Edit Issue {issue['issue_id']}",
                value=issue["description"],
                key=f"edit_{issue['issue_id']}"
            )

            if accept and not reject:

                approved_issues.append({

                    "issue_id":
                        issue["issue_id"],

                    "issue_name":
                        issue["issue_name"],

                    "description":
                        edited_text,

                    "risk":
                        issue["risk"]
                })

                
        # ---------------------------------------------
        # AO APPROVED ISSUES
        # ---------------------------------------------

        st.subheader(
            "AO Approved Issues"
        )

        if approved_issues:

            st.json(
                approved_issues
            )

        else:

            st.info(
                "No issues approved yet."
            )

        # ---------------------------------------------
        # NOTICE GENERATION
        # ---------------------------------------------

        st.subheader(
            "Notice Generation"
        )

        generate_notice_btn = st.button(
            "Generate Notice u/s 142(1)"
        )

        if generate_notice_btn:

            if len(approved_issues) == 0:

                st.warning(
                    "Please approve at least one issue."
                )

            else:

                with st.spinner(
                    "Drafting Notice..."
                ):

                    draft_notice = generate_notice(

                        profile,

                        approved_issues
                    )

                    st.session_state[
                        "draft_notice"
                    ] = draft_notice


        # ------------------------------------------------
        # RULE RESULTS
        # ------------------------------------------------

        st.subheader(
            "Rule Results"
        )

        for item in findings:

            if item["status"] == "PASS":

                st.success(
                    item["message"]
                )

            else:

                st.error(
                    item["message"]
                )


        # ------------------------------------------------
        # AI SUMMARY
        # ------------------------------------------------

        summary = generate_summary(
            findings
        )

        st.subheader(
            "AI Summary"
        )

        st.code(
            summary
        )


        # ------------------------------------------------
        # AI RECOMMENDATION
        # ------------------------------------------------

        with st.spinner(
            "Generating AI Recommendation..."
        ):

            recommendation = generate_recommendation(

                summary,

                risk["risk_score"],

                risk["risk_level"]
            )

        st.subheader(
            "AI Officer Recommendation"
        )

        st.write(
            recommendation
        )


        # ------------------------------------------------
        # AI FRAUD ANALYSIS
        # ------------------------------------------------

        st.subheader(
            "AI Fraud Analysis"
        )

        fraud_analysis = detect_fraud(

            profile,

            findings,

            risk["risk_score"],

            risk["risk_level"]
        )

        st.write(
            fraud_analysis
        )


        # ------------------------------------------------
        # OFFICER ACTION
        # ------------------------------------------------

        st.subheader(
            "Suggested Action"
        )

        if risk["risk_level"] == "HIGH":

            st.error(
                "Recommended Action: Initiate Scrutiny Proceedings"
            )

        elif risk["risk_level"] == "MEDIUM":

            st.warning(
                "Recommended Action: Seek Clarification from Taxpayer"
            )

        else:

            st.success(
                "Recommended Action: No Major Discrepancies Found"
            )


        # ---------------------------------------------
        # DRAFT NOTICE
        # ---------------------------------------------

        if "draft_notice" in st.session_state:

            st.subheader(
                "Draft Notice u/s 142(1)"
            )

            st.text_area(

                "Generated Notice",

                value=st.session_state[
                    "draft_notice"
                ],

                height=700
            )

            st.subheader(
                "AO Feedback"
            )

            feedback = st.text_area(

                "Provide Feedback",

                placeholder="""
        Examples:

        Remove Issue #2

        Add Bank Statement Requirement

        Ask for Capital Gain Documents
        """
            )

            if st.button(
                "Refine Notice"
            ):

                refined_notice = refine_notice(

                    st.session_state[
                        "draft_notice"
                    ],

                    feedback
                )

                st.session_state[
                    "refined_notice"
                ] = refined_notice


        # ---------------------------------------------
        # REFINED NOTICE
        # ---------------------------------------------

        if "refined_notice" in st.session_state:

            st.subheader(
                "Refined Notice"
            )

            st.text_area(

                "Refined Notice",

                value=st.session_state[
                    "refined_notice"
                ],

                height=700
            )


        # ---------------------------------------------
        # APPROVE NOTICE
        # ---------------------------------------------

        if (
            "draft_notice" in st.session_state
            or
            "refined_notice" in st.session_state
        ):

            if st.button(
                "Approve Notice"
            ):

                din = generate_din()

                notice_to_sign = (

                    st.session_state.get(
                        "refined_notice"
                    )

                    or

                    st.session_state.get(
                        "draft_notice"
                    )
                )

                dsc = apply_dsc(
                    notice_to_sign
                )

                st.session_state[
                    "din"
                ] = din

                st.session_state[
                    "dsc"
                ] = dsc


        # ---------------------------------------------
        # DIN DETAILS
        # ---------------------------------------------

        if "din" in st.session_state:

            st.subheader(
                "Document Identification Number"
            )

            st.success(

                st.session_state[
                    "din"
                ]
            )


        # ---------------------------------------------
        # DSC
        # ---------------------------------------------

        if "dsc" in st.session_state:

            st.subheader(
                "Digital Signature"
            )

            st.code(

                st.session_state[
                    "dsc"
                ]
            )


        # ---------------------------------------------
        # GENERATE PDF
        # ---------------------------------------------

        if (
            (
                "draft_notice" in st.session_state
                or
                "refined_notice" in st.session_state
            )
            and
            "din" in st.session_state
            and
            "dsc" in st.session_state
        ):

            if st.button(
                "Generate Final PDF"
            ):

                output_file = (
                    "Final_Notice.pdf"
                )

                notice_for_pdf = (

                    st.session_state.get(
                        "refined_notice"
                    )

                    or

                    st.session_state.get(
                        "draft_notice"
                    )
                )

                create_notice_pdf(

                    notice_for_pdf,

                    st.session_state[
                        "din"
                    ],

                    st.session_state[
                        "dsc"
                    ],

                    output_file
                )

                st.session_state[
                    "pdf_file"
                ] = output_file

                st.success(
                    "PDF Generated Successfully"
                )


        if "pdf_file" in st.session_state:

            with open(

                st.session_state[
                    "pdf_file"
                ],

                "rb"

            ) as pdf:

                st.download_button(

                    label=
                    "Download Final Notice",

                    data=pdf,

                    file_name=
                    "Final_Notice.pdf",

                    mime=
                    "application/pdf"
                )



        # ------------------------------------------------
        # NOTICE CONTENT
        # ------------------------------------------------

        if notice_text:

            st.subheader(
                "Notice Content"
            )

            st.text_area(

                "Notice",

                notice_text,

                height=300
            )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )

        st.subheader(
            "Full Error Trace"
        )

        st.code(
            traceback.format_exc()
        )