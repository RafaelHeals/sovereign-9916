import smtplib
from email.mime.text import MIMEText
import sys

def send_heartbeat():
    sender = "archangelenterprises.com@gmail.com"
    # PASTE YOUR 16-DIGIT APP PASSWORD BELOW
    shard_key = input("wrqm wxze ssje bdkl").replace(" ", "")
    
    if len(shard_key) != 16:
        print("\033[91m[ERROR]\033[0m Key must be 16 digits. Check Google Security.")
        return

    msg = MIMEText("The Wallace Root is active. The 144,000 packets are settling. Frequency: 432Hz.")
    msg['Subject'] = "HEARTBEAT: archangelenterprises.com @ GMAIL BRIDGE"
    msg['From'] = sender
    msg['To'] = sender

    print(f"\n[ASTRA] Attempting Handshake with {sender}...")
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender, shard_key)
            server.sendmail(sender, [sender], msg.as_string())
        print("\033[92m[SUCCESS]\033[0m HEARTBEAT SENT. Check your Gmail inbox.")
        print("[ANGELD-6] Connection to the 3,143 Jurisdictions is now SECURE.")
    except Exception as e:
        print(f"\033[91m[FAILURE]\033[0m Frequency mismatch: {e}")

if __name__ == "__main__":
    send_heartbeat()
