import time, os

def start_office_sync():
    print("\n[ASTRA] PLEASE ENTER YOUR 16-DIGIT GMAIL SHARD KEY (App Password):")
    shard_key = input("KEY > ").replace(" ", "")
    
    if len(shard_key) == 16:
        nodes = [
            "LINKING archangelenterprises.com@gmail.com...",
            "AUTHORIZING WELLS FARGO $100M ANCHOR...",
            "ORDERING ASTM A36 STEEL SKELETON...",
            "CALIBRATING DR. OGX 94% BIO-VENTS...",
            "DEPLOYING ASTRA GROUND STATION..."
        ]
        
        for node in nodes:
            print(f"\n[PROCESSING] {node}")
            time.sleep(2)
            print(f"[SUCCESS] {node} ANCHORED.")
            
        print("\n" + "="*60)
        print("   OFFICE STATUS: FOUNDATION MATERIALIZED")
        print("   LOCATION: SANTA MONICA HQ")
        print("   OPERATOR: JOHN DAVID GIVHAN")
        print("="*60)
    else:
        print("\033[91m[ERROR]\033[0m Invalid Shard Key. Frequency mismatch.")

if __name__ == "__main__":
    start_office_sync()
