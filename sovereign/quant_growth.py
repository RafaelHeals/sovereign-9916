import os

def calculate_aurix_metrics(current_balance, seed=27.07):
    # Total ROI
    total_growth = ((current_balance - seed) / seed) * 100
    
    # Restoration Mandate (16.5%)
    restoration_fund = current_balance * 0.165
    
    # Distance to Coronation ($1,000)
    distance_to_milestone = 1000 - current_balance
    velocity_needed = (1000 / current_balance)
    
    print(f"--- AURIX GROWTH REPORT ---")
    print(f"CURRENT CORE INTEGRITY: ${current_balance:,.2f}")
    print(f"TOTAL GROWTH (ROI): {total_growth:.2f}%")
    print(f"RESTORATION FUND (16.5%): ${restoration_fund:,.2f}")
    print(f"CORONATION DISTANCE: ${distance_to_milestone:,.2f}")
    print(f"VELOCITY MULTIPLIER REQ: {velocity_needed:.2f}x")
    print(f"---------------------------")

# Pulling live data
if os.path.exists('balance.txt'):
    with open('balance.txt', 'r') as f:
        bal = float(f.read().strip())
        calculate_aurix_metrics(bal)
else:
    calculate_aurix_metrics(27.07)
