import smtplib
import ssl
from email.message import EmailMessage


SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "abdoullahaljersi@gmail.com"     # <-- CHANGE THIS TO YOUR EMAIL
SENDER_PASSWORD = "evvy earz snyv upua"     # <-- CHANGE THIS TO YOUR APP PASSWORD (do NOT use your regular email password)


users = [
    {"name": "XYX", "email": "xyz", "pin": "1234"},
]


def send_credentials(user):
    message = EmailMessage()
    message["From"] = SENDER_EMAIL
    message["To"] = user["email"]
    message["Subject"] = "Your DAUST System Access Credentials"

    message.set_content(f"""
Hello {user['name']},

Your DAUST system access credentials are:

Email: {user['email']}
PIN: {user['pin']}

Please keep this information confidential.

If you experience any issues, contact DAUST IT Support.

Best regards,
DAUST IT Team
""")

    context = ssl.create_default_context()

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls(context=context)
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(message)


for user in users:
    try:
        send_credentials(user)
        print("[OK] Sent to", user["email"])
    except Exception as e:
        print("[ERROR] Failed for", user["email"], ":", e)

