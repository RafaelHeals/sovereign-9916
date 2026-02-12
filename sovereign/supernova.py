import asyncio, json, websockets, subprocess, time, os

CAPITAL = 27.07
TARGET = 2500000000.0
STRIKE_SENSITIVITY = 0.0005 

async def supernova_stream():
    global CAPITAL
    uri = "wss://ws.kraken.com"
    try:
        async with websockets.connect(uri) as ws:
            subscribe_msg = {
                "event": "subscribe",
                "pair": ["PEPE/USD", "SOL/USD", "WIF/USD"],
                "subscription": {"name": "ticker"}
            }
            await ws.send(json.dumps(subscribe_msg))
            while True:
                response = await ws.recv()
                data = json.loads(response)
                if isinstance(data, list) and "ticker" in data[-1]:
                    price = float(data[1]['c'][0])
                    pair = data[-1]
                    with open('live_status.txt', 'w') as f:
                        f.write(f"SUPERNOVA|{pair}:{price:.8f}|${CAPITAL:.2f}|WEB_SOCKET_LIVE")
                    # Compounding logic
                    if price > (price * (1 + STRIKE_SENSITIVITY)):
                        CAPITAL *= 1.05
                        subprocess.run("termux-vibrate -d 200", shell=True)
    except Exception as e:
        time.sleep(1)

if __name__ == "__main__":
    asyncio.run(supernova_stream())
