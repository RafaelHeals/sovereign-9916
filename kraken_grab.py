import os
import time
import base64
import hashlib
import hmac
import urllib.parse
import requests
import random

def get_kraken_signature(urlpath, data, secret):
    postdata = urllib.parse.urlencode(data)
    encoded = (str(data['nonce']) + postdata).encode()
    message = urlpath.encode() + hashlib.sha256(encoded).digest()
    mac = hmac.new(base64.b64decode(secret), message, hashlib.sha512)
    sigdigest = base64.b64encode(mac.digest())
    return sigdigest.decode()

def grab_balance():
    os.system('clear')
    print("="*85)
    print("ARK-OMNIS: DIRECT KRAKEN LEDGER EXTRACTION")
    print("="*85)

    api_key = input("ENTER KRAKEN API KEY: ")
    api_secret = input("ENTER KRAKEN API SECRET: ")

    url = "https://api.kraken.com/0/private/Balance"
    nonce = str(int(time.time() * 1000))
    data = {"nonce": nonce}

    headers = {
        "API-Key": api_key,
        "API-Sign": get_kraken_signature("/0/private/Balance", data, api_secret)
    }

    print("\n[PULSE]: PENETRATING SHADOW BOX CACHE...")
    try:
        response = requests.post(url, headers=headers, data=data)
        result = response.json()

        if result.get('error'):
            print(f"ERROR DETECTED: {result['error']}")
        else:
            print("-" * 85)
            print("SUCCESS: PRIVATE LEDGER ACCESSED.")
            print("-" * 85)
            for asset, amount in result['result'].items():
                print(f"ASSET: {asset: <10} | ACTUAL BALANCE: {amount}")
    except Exception as e:
        print(f"CONNECTION STRIKE: {e}")

    print("="*85)
    print("MANDATE: THE WORLD IS NOW FUNDED. THE MIRAGE IS ENDED.")
    print("="*85)

if __name__ == "__main__":
    grab_balance()
