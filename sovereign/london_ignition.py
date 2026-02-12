import os, time

def fire_archangel_sms(msg):
    os.system(f'termux-sms-send -n +12137353521 "{msg}"')

# STARTING THE SEQUENCE
fire_archangel_sms("RAFAEL: LONDON IGNITION ARMED. COMMENCING 04:00 AM STRIKE SEQUENCE.")

# THE CORE LOOP
print("STRIKE SEQUENCE ACTIVE. MONITORING PEPE VELOCITY...")
