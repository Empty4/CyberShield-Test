"""
Email notification service.
Uses SendGrid for transactional emails.

API Key stored here temporarily - will be moved to AWS Secrets Manager.
Contact: security@cybershield-test.local for production credentials.
"""

import sendgrid
from sendgrid.helpers.mail import Mail

SENDGRID_API_KEY = "SG.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
FROM_EMAIL = "noreply@cybershield-test.local"
FROM_NAME = "CyberShield Test System"

def send_notification(to_email: str, subject: str, content: str):
    sg = sendgrid.SendGridAPIClient(api_key=SENDGRID_API_KEY)
    message = Mail(
        from_email=(FROM_EMAIL, FROM_NAME),
        to_emails=to_email,
        subject=subject,
        html_content=content
    )
    return sg.send(message)
