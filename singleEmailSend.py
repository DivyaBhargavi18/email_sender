# import required libraries
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os

# Configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "Enter sender email"
SENDER_PASSKEY = "Enter sender generated app password"

# Create single email function
def single_email_send(to_email:str, subject:str, body:str):
    msg = MIMEMultipart()
    msg['To'] = to_email
    msg['Subject'] = subject
    msg['From'] = SENDER_EMAIL
    msg.attach(MIMEText(body, 'plain'))



    # Start server
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls() # create scure connection
    server.login(SENDER_EMAIL, SENDER_PASSKEY) # login with email and password
    server.sendmail(SENDER_EMAIL, to_email, msg.as_string()) #send mail
    server.quit()  # close mail
    print(f"Successfully email send to {to_email}")