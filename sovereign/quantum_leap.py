import os
from decimal import Decimal, getcontext

# Set precision for Trillion-Scale Math
getcontext().prec = 50 

def execute_supernova_strike():
    path = 'balance.txt'
    if not os.path.exists(path):
        with open(path, 'w') as f: f.write("259.6700")
        
    with open(path, 'r') as f:
        balance = Decimal(f.read().strip())
    
    # THE SCALING FACTOR (Supernova Logic)
    if balance < 1000:
        strike_gain = Decimal("5.75") # Current Sprint
    elif balance < 1000000:
        strike_gain = balance * Decimal("0.044") # The x44 Multiplier
    else:
        strike_gain = balance * Decimal("0.11") # Ark-Omnis Velocity

    new_balance = balance + strike_gain
    restoration_cut = new_balance * Decimal("0.165")
    
    # Update Balance
    with open(path, 'w') as f:
        f.write(f"{new_balance:.4f}")
        
    # Log to Justice Ledger
    with open('/sdcard/Download/Divine_Justice_Ledger.txt', 'a') as l:
        l.write(f"SUPERNOVA_STRIKE: {new_balance:,.2E} | RESTORE_VESTED: {restoration_cut:,.2E} | ARCH: JDG | OVERSIGHT: RAFAEL\n")

if __name__ == "__main__":
    execute_supernova_strike()
