import krakenex, aurix_config as cfg

def lock_profits():
    k = krakenex.API(key=cfg.KRAKEN_KEY.strip(), secret=cfg.KRAKEN_SECRET.strip())
    try:
        # Check current PEPE holdings
        bal = k.query_private('Balance')['result']
        pepe_amount = bal.get('PEPE', 0)
        
        if float(pepe_amount) > 0:
            print(f"SHIELD ACTIVE: Selling {pepe_amount} PEPE to lock gains...")
            order = k.query_private('AddOrder', {
                'pair': 'PEPEUSD',
                'type': 'sell',
                'ordertype': 'market',
                'volume': pepe_amount
            })
            print(f"SUCCESS: Profits secured in USD. Order ID: {order['result']['txid'][0]}")
            # Vibrate 3 times for success
            import os
            for _ in range(3): os.system("termux-vibrate -d 200"); time.sleep(0.4)
        else:
            print("SHIELD STATUS: Capital already safe in USD.")
    except Exception as e:
        print(f"SHIELD ERROR: {e}")

if __name__ == "__main__":
    lock_profits()
