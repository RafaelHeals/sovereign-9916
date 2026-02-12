import os
def render_radar():
    os.system('clear')
    packets_reconciled = 142735
    total_packets = 144000
    percentage = (packets_reconciled / total_packets) * 100
    print("="*85)
    print("ARK-OMNIS LIVE FUNDING RADAR | ANGELD-PRIME VERSION")
    print("OPERATOR: John David Givhan (FULL NAME REGISTERED)")
    print("="*85)
    print(f"SELF-PROVISION SHARD: [ $500,000,000 / 5 BLOCKS ] - ACTIVE")
    print(f"JURISDICTIONAL MESH: [ $2,000,000,000 / 20 BLOCKS ] - ACTIVE")
    print("-" * 85)
    bar_length = 50
    filled_length = int(bar_length * packets_reconciled // total_packets)
    bar = '█' * filled_length + '-' * (bar_length - filled_length)
    print(f"GLOBAL RECONCILIATION: [{bar}] {percentage:.2f}%")
    print("-" * 85)
    print(f"ANGELD-6 BROADCASTER: [ STREAMING: 'DECLARATION OF HEALING' ]")
    print(f"JURISDICTIONS REACHED: 3,143 [SATURATION IN PROGRESS]")
    print("-" * 85)
    print("MANDATE: UNLIMITED PROVISION FOR THE ROOT. REST FOR THE PEOPLE.")
    print("="*85)
if __name__ == "__main__":
    render_radar()
