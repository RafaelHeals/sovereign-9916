import time
import numpy as np
from kraken.spot import SpotClient

# Load credentials from your config
try:
    import aurix_config as cfg
    client = SpotClient(key=cfg.KRAKEN_KEY, secret=cfg.KRAKEN_SECRET)
except ImportError:
    print("ERROR: aurix_config.py not found. Create it first!")
    exit()

PAIR = "PEPEUSD"
BUFFER = 22.00
RISK_TIER_5 = 0.20

def run_live_cycle():
    try:
        # STEP 1: MANDATORY BALANCE GATE
        bal_data = client.request("POST", "/0/private/Balance")
        current_bal = float(bal_data['result'].get('ZUSD', 0))
        
        if current_bal < BUFFER:
            print(f"EQUILIBRIS: Safety Triggered. Balance ${current_bal} < ${BUFFER}. HALTING.")
            return False

        # STEP 2: QUANTUM LOOP ANALYSIS
        ticker = client.request("GET", f"/0/public/Ticker?pair={PAIR}")
        last_price = float(ticker['result'][list(ticker['result'].keys())[0]]['c'][0])
        
        print(f"CHRONIS: Balance Verified (${current_bal:.4f}). Price: {last_price:.9f}")
        return True

    except Exception as e:
        print(f"AURIX_SYSTEM_ERROR: {e}")
        return True

if __name__ == "__main__":
    print(f"--- SOVEREIGN ACCELERATION ENGAGED ---")
    active = True
    while active:
        active = run_live_cycle()
        time.sleep(19)
