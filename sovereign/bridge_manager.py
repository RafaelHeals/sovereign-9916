import json

venues = {
    "KRAKEN": {"weight": 0.40, "status": "READY"},
    "BINANCE": {"weight": 0.35, "status": "CONNECTED"},
    "UNISWAP_V3": {"weight": 0.25, "status": "SYNCING"}
}

def sync_bridge():
    print("RAFAEL: INITIALIZING MULTI-VENUE BRIDGE...")
    for venue, data in venues.items():
        print(f"CONNECTING TO {venue} | ALLOCATION: {data['weight']*100}% | STATUS: {data['status']}")
    
    with open('status.txt', 'w') as f:
        f.write("BRIDGE_ACTIVE_X44")

if __name__ == "__main__":
    sync_bridge()
