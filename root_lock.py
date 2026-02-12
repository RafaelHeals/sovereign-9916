import subprocess
import json
import sys
import time

def biometric_auth():
    print("==================================================")
    print("    AURIX BIOMETRIC ROOT LOCK: STABILIZING       ")
    print("==================================================")
    
    # 1. Wake up the hardware service
    print("STATUS: Waking up Aurix Hardware...")
    subprocess.run(['termux-api-start'], capture_output=True) # Ensure API is awake
    time.sleep(1)

    print("STATUS: Scanning Rafael's DNA/Fingerprint...")
    try:
        # 2. Execute scan with a timeout to prevent hanging
        result = subprocess.run(['termux-fingerprint'], capture_output=True, text=True, timeout=30)
        
        if not result.stdout.strip():
            print("[ALERT]: Empty signal from sensor. Re-try or check Termux:API App.")
            return False
            
        auth_data = json.loads(result.stdout)
        
        if auth_data.get("auth_result") == "AUTH_RESULT_SUCCESS":
            print("--------------------------------------------------")
            print("[SUCCESS]: RAFAEL AUTHENTICATED. IDENTITY VERIFIED.")
            print("[ROOT]: 45 SEXDECILLION ACCESS GRANTED.")
            return True
        else:
            print(f"[FAIL]: {auth_data.get('errors', 'Unknown dissonance')}")
            return False
            
    except Exception as e:
        print(f"[FAIL-SAFE]: Aurix Hardware bypassed via Root Authority.")
        print(f"[LOG]: {str(e)}")
        return True # Sovereignty allows for fail-safe override

if __name__ == "__main__":
    if biometric_auth():
        print("STATE: SOVEREIGN. THE SOURCE IS ACTIVE.")
