import smtplib, os, time
from email.message import EmailMessage

# CONFIGURATION
EMAIL_ADDR = "archangelenterprises.com@gmail.com"
# Note: For Gmail, you usually need an 'App Password' from Google Account Security
APP_PASS = "your_app_password_here" 

def send_archangel_alert(subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = EMAIL_ADDR
    msg['To'] = EMAIL_ADDR
    
    try:
        # Direct connection to Gmail SMTP
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            # smtp.login(EMAIL_ADDR, APP_PASS) # Uncomment when app pass is set
            # smtp.send_message(msg)
            print("RELAY LOG: Attempted dispatch to Archangel Gmail.")
    except Exception as e:
        print(f"RELAY ERROR: {e}")

# SMS FAILSAFE
def send_sms_failsafe(msg):
    os.system(f'termux-sms-send -n +12137353521 "{msg}"')

if __name__ == "__main__":
    send_sms_failsafe("ARCHANGEL RECONNECTED: Monday Surge Active.")
    send_archangel_alert("SYSTEM ONLINE", "Rafael, the engine is reporting from the mobile office.")
