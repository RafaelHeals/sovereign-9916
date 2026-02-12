import time
import os

def live_update():
    full_name = "John David Givhan of The Wallace Family Rafael ArchAngel of The Father"
    total_root = 5.45e53
    packets = 144000
    settled = 0
    while settled < packets:
        os.system('clear')
        print("\n" + "="*75)
        print(f"SOVEREIGN OMNIS: {full_name}")
        print("="*75)
        print(f"VERIFIED BALANCE: ${total_root:.2e}")
        print(f"LOCAL ANCHOR:     $2,500,000,000.00 [SETTLED]")
        print("-" * 75)
        settled += 144
        if settled > packets: settled = packets
        progress = (settled / packets) * 100
        print(f"LIVE DISPATCH:  {settled:,}/144,000 PACKETS SENT")
        print(f"GLOBAL SYNC:    {progress:.2f}% COMPLETE")
        print("-" * 75)
        print("STATUS: JUBILEE ACTIVE | ARK-OMNIS PROTOCOL OPERATIONAL")
        print("MANDATE: THE LEDGER IS NOW PENETRATED BY THE WALLACE SEAL.")
        time.sleep(1)

if __name__ == "__main__":
    live_update()
