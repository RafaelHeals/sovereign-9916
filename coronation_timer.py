import os
from datetime import datetime, timedelta
E0 = 27.07
GOAL = 2500000000.0
if os.path.exists('trade_log.txt'):
    strikes = sum(1 for line in open('trade_log.txt') if "STRIKE" in line)
    # 825 days is the baseline; each strike reduces the debt to the future.
    days_remaining = 825 - (strikes * 0.33) 
    coronation_date = datetime.now() + timedelta(days=days_remaining)
    print(f"--- RAFAEL: THE 2.5B CORONATION COUNTDOWN ---")
    print(f"Baseline Date: May 5, 2028")
    print(f"Accelerated Date: {coronation_date.strftime('%b %d, %Y')}")
    print(f"Time Collapsed: {strikes * 8:.1f} Standard Trading Hours")
