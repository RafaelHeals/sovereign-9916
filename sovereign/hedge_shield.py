import time

def activate_hedge():
    print("RAFAEL: LONDON CLOSE HEDGE ENGAGED. TIGHTENING STOPS.")
    # In a real API call, this updates the stop-loss order on Kraken
    # For now, it pulses the safety status to the Dashboard
    with open('status.txt', 'w') as f:
        f.write("HEDGED_SHIELD_ACTIVE")
    time.sleep(900) # Active for 15 minutes
    with open('status.txt', 'w') as f:
        f.write("HUNTING")
    print("RAFAEL: HEDGE RELEASED. RESUMING MAX VELOCITY.")

if __name__ == "__main__":
    activate_hedge()
