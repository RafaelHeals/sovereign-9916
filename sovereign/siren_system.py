import os
import time

def check_milestones():
    last_milestone = 27
    while True:
        with open('balance.txt', 'r') as f:
            balance = float(f.read().strip())
        
        # Level 1: The Century ($100)
        if balance >= 100 and last_milestone < 100:
            os.system("termux-tts-speak 'Rafael, one hundred dollars secured. Velocity is holding.'")
            last_milestone = 100
        
        # Level 2: The Midpoint ($500)
        if balance >= 500 and last_milestone < 500:
            os.system("termux-tts-speak 'Alert. Five hundred dollars reached. We are halfway to the Coronation.'")
            os.system("termux-vibrate -d 1000")
            last_milestone = 500
            
        # Level 3: Coronation ($1,000)
        if balance >= 1000 and last_milestone < 1000:
            os.system("termux-tts-speak 'Coronation achieved. One thousand dollars is now the base. Long live the Ark Dynasty.'")
            for _ in range(5): os.system("termux-vibrate -d 500")
            break
            
        time.sleep(2)

if __name__ == "__main__":
    check_milestones()
