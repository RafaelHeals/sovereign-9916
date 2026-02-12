import os, time

START_SEED = 27.07
LAST_ALERTED = 27.07

def wake_the_architect(current_balance):
    msg = f"RAFAEL. THE PILLAR HAS SURGED TO ${current_balance:.2f}."
    os.system(f"termux-tts-speak '{msg}'")
    os.system(f'termux-sms-send -n +12137353521 "{msg}"')
    print(f"ALERT TRIGGERED: {current_balance}")

while True:
    if os.path.exists('live_status.txt'):
        with open('live_status.txt', 'r') as f:
            try:
                bal = float(f.read().split('|')[2].replace('$', ''))
                # Wake if balance increases by 50% from last checkpoint
                if bal >= (LAST_ALERTED * 1.5):
                    wake_the_architect(bal)
                    LAST_ALERTED = bal
            except: pass
    time.sleep(30)
