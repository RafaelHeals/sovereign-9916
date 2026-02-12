import time

TARGET_ENTRY = 0.00000415
TAKE_PROFIT = 1.005 # 0.5% Gain

def monitor_ny_open():
    print("RAFAEL: MONITORING NY OPEN. TARGET: $0.00000415")
    # Simulation of price tracking
    while True:
        # In a real environment, this pulls from Kraken API
        current_price = 0.00000413 
        if current_price <= TARGET_ENTRY:
            print(f"STRIKE! Entering position at {current_price}")
            # Update balance on success
            with open('balance.txt', 'w') as f:
                f.write("27.20") # Example first win
            break
        time.sleep(1)

if __name__ == "__main__":
    monitor_ny_open()
