import smtplib

from email.message import EmailMessage

from dotenv import load_dotenv

import os

load_dotenv(dotenv_path='.env')


def send_email():

    print("Sending email report...")

    sender = os.getenv('EMAIL_SENDER')

    password = os.getenv('EMAIL_PASSWORD')

    receiver = os.getenv('EMAIL_RECEIVER')

    msg = EmailMessage()

    msg['Subject'] = 'ETL Pipeline Report'

    msg['From'] = sender

    msg['To'] = receiver

    msg.set_content(
        'ETL Pipeline executed successfully.'
    )

    # Attach HTML report
    with open(
        'reports/html/report.html',
        'rb'
    ) as f:

        file_data = f.read()

    msg.add_attachment(
        file_data,
        maintype='text',
        subtype='html',
        filename='report.html'
    )

    # Send email
    with smtplib.SMTP_SSL(
        'smtp.gmail.com',
        465
    ) as smtp:

        smtp.login(
            sender,
            password
        )

        smtp.send_message(msg)

    print("Email sent successfully.")

    print("Sending email report...")

    sender = os.getenv('EMAIL_SENDER')

    password = os.getenv('EMAIL_PASSWORD')

    receiver = os.getenv('EMAIL_RECEIVER')

    msg = EmailMessage()

    msg['Subject'] = 'ETL Pipeline Report'

    msg['From'] = sender

    msg['To'] = receiver

    msg.set_content(
        'ETL Pipeline executed successfully.'
    )

    # Attach HTML report
    with open(
        'reports/html/report.html',
        'rb'
    ) as f:

        file_data = f.read()

    msg.add_attachment(
        file_data,
        maintype='text',
        subtype='html',
        filename='report.html'
    )

    # Send email
    with smtplib.SMTP_SSL(
        'smtp.gmail.com',
        465
    ) as smtp:

        smtp.login(
            sender,
            password
        )

        smtp.send_message(msg)

    print("Email sent successfully.")