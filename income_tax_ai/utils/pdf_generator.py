from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.enums import (
    TA_CENTER
)


def create_notice_pdf(
        notice_text,
        din,
        dsc,
        output_file):

    doc = SimpleDocTemplate(
        output_file
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    elements = []

    # ---------------------------------
    # HEADER
    # ---------------------------------

    elements.append(

        Paragraph(

            "INCOME TAX DEPARTMENT",

            title_style
        )
    )

    elements.append(

        Paragraph(

            "Government of India",

            styles["Heading2"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    # ---------------------------------
    # DIN
    # ---------------------------------

    elements.append(

        Paragraph(

            f"<b>DIN:</b> {din}",

            styles["Normal"]
        )
    )

    elements.append(

        Paragraph(

            "<b>F.No.:</b> AUTO-GENERATED",

            styles["Normal"]
        )
    )

    elements.append(

        Paragraph(

            f"<b>Date:</b> {datetime.now().strftime('%d/%m/%Y')}",

            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    # ---------------------------------
    # NOTICE CONTENT
    # ---------------------------------

    elements.append(

        Paragraph(

            notice_text.replace(
                "\n",
                "<br/>"
            ),

            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 30)
    )

    # ---------------------------------
    # AO SIGNATURE
    # ---------------------------------

    elements.append(

        Paragraph(

            "<b>Yours faithfully,</b>",

            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 10)
    )

    elements.append(

        Paragraph(

            "<b>The Assessing Officer</b>",

            styles["Normal"]
        )
    )

    elements.append(

        Paragraph(

            "Income Tax Department",

            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 30)
    )

    # ---------------------------------
    # DSC SECTION
    # ---------------------------------

    elements.append(

        Paragraph(

            "<b>DIGITALLY SIGNED</b>",

            styles["Heading2"]
        )
    )

    elements.append(
        Spacer(1, 10)
    )

    elements.append(

        Paragraph(

            dsc.replace(
                "\n",
                "<br/>"
            ),

            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    # ---------------------------------
    # FOOTER
    # ---------------------------------

    elements.append(

        Paragraph(

            """
            This is a system-generated document.
            Generated through AI Assisted Income Tax
            Scrutiny and Notice Generation System.
            """,

            styles["Italic"]
        )
    )

    doc.build(
        elements
    )
