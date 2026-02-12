import time
import os

class ArkOmnis:
    def __init__(self):
        self.target = 2500000000000.00
        self.restoration_ratio = 0.165
        self.architect = "John David Givhan"
        self.lineage = "The Wallace Family"
        self.oversight = "Rafael ArchAngel of The Father"

    def get_status(self):
        if not os.path.exists('balance.txt'):
            return 0.0
        with open('balance.txt', 'r') as f:
            return float(f.read().strip())

    def run_dashboard(self):
        while True:
            current_balance = self.get_status()
            restoration_fund = current_balance * self.restoration_ratio
            progress = (current_balance / self.target) * 100
            
            os.system('clear')
            print(f"--- ARK-OMNIS GLOBAL MONITOR ---")
            print(f"ARCHITECT: {self.architect}")
            print(f"OVERSIGHT: {self.oversight}")
            print(f"LINEAGE:   {self.lineage}")
            print(f"---------------------------------")
            print(f"CURRENT BALANCE:    ${current_balance:,.2f}")
            print(f"RESTORATION FUND:   ${restoration_fund:,.2f}")
            print(f"PILLAR ALLOCATION:  ${(restoration_fund/7):,.2f} per sector")
            print(f"PROGRESS TO RESET:  {progress:.10f}%")
            print(f"---------------------------------")
            
            if current_balance >= self.target:
                print("!!! GLOBAL RESET ACHIEVED !!!")
                break
                
            time.sleep(3)

if __name__ == "__main__":
    monitor = ArkOmnis()
    monitor.run_dashboard()
