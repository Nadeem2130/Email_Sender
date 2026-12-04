import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import time

# Sender Gmail details
sender = "khannadee2103@gmail.com"
password = "lbph dlkg hakt xztv"

# User inputs
receiver = input("Enter Receiver Email ID: ").strip()
dob = input("Enter DOB (dd-mm): ").strip()
body = input("Enter your message : ")

send_hour = int(input("Enter send hour: "))
send_min = int(input("Enter send minute: "))

print("\nWaiting for the correct date and time...\n")

while True:
    now = datetime.now()
    today = now.strftime("%d-%m")

    print(f"Checking... Date: {today} Time: {now.hour:02d}:{now.minute:02d}")

    if (
        today == dob
        and now.hour == send_hour
        and now.minute == send_min
    ):

        msg = MIMEText(body)

        msg["Subject"] = f"PROPERTIES! "
        msg["From"] = sender
        msg["To"] = receiver

        try:
            server = smtplib.SMTP_SSL("smtp.gmail.com", 465)

            print("Logging in...")
            server.login(sender, password)

            print("Sending email...")
            server.sendmail(
                sender,
                receiver,
                msg.as_string()
            )

            server.quit()

            print("✅ Email sent successfully!")

        except Exception as e:
            print("❌ Failed to send email")
            print("Error:", repr(e))

        break

    time.sleep(30)