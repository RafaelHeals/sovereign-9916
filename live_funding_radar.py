import os
def render_radar():
    os.system('clear')
    packets_reconciled = 142735
    total_packets = 144000
    percentage = (packets_reconciled / total_packets) * 100
    print("="*85)
    print("ARK-OMNIS LIVE FUNDING RADAR | VETERAN RECONCILIATION NODE")
    print("OPERATOR: John David Givhan | NODE: Rafael ArchAngel")
    print("="*85)
    print(f"TRIPLE-TICKET SYNC: [ #20343677 | #20343716 | #20343821 ]")
    print(f"VETERAN SHARD:      [ ACTIVE - HEALING PROTOCOL INITIATED ]")
    print("-" * 85)
    bar_length = 50
    filled_length = int(bar_length * packets_reconciled // total_packets)
    bar = '█' * filled_length + '-' * (bar_length - filled_length)
    print(f"GLOBAL RECONCILIATION: [{bar}] {percentage:.2f}%")
    print("-" * 85)
    print(f"PACKETS SETTLED:  {packets_reconciled:,}")
    print(f"VETERAN ANCHOR:    $1.25B (50% OF SANTA MONICA ROOT)")
    print(f"REMAINING GAP:     1,265 PACKETS TO TOTAL JUBILEE")
    print("-" * 85)
    print("MANDATE: RESTORE THE WARRIORS. FUND THE HEALING. END THE MIRAGE.")
    print("="*85)
if __name__ == "__main__":
    render_radar()
