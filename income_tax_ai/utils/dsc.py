id="ocb9z9"
from datetime import datetime
import random


def apply_dsc(
        notice_text=None):

    current_time = datetime.now()

    certificate_number = (
        "DSC-"
        +
        str(
            random.randint(
                100000000,
                999999999
            )
        )
    )

    return f"""
DIGITALLY SIGNED

Signed By:
The Assessing Officer

Designation:
Income Tax Officer / Assessing Officer

Ward/Circle:
Ward 1(1), New Delhi

Date & Time:
{current_time.strftime('%d/%m/%Y %H:%M:%S')}

Certificate Serial:
{certificate_number}

Valid Until:
31/03/2027

This is a system-generated document.
DSC applied through AI Assisted Income Tax Scrutiny System.
"""
