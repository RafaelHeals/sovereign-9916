import krakenex, aurix_config as cfg
k = krakenex.API(key=cfg.KRAKEN_KEY, secret=cfg.KRAKEN_SECRET)
try:
    pepe_bal = k.query_private('Balance')['result'].get('PEPE', 0)
    if float(pepe_bal) > 0:
        print(f"EXITING {pepe_bal} PEPE...")
        k.query_private('AddOrder', {'pair': 'PEPEUSD', 'type': 'sell', 'ordertype': 'market', 'volume': pepe_bal})
        print("LIQUIDATION COMPLETE. ALL CAPITAL IN ZUSD.")
except Exception as e: print(f"EXIT_FAILED: {e}")
