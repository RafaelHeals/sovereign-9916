#!/bin/bash
while true; do
    LAST_BAL=$(cat ~/sovereign/balance.txt)
    python3 ~/sovereign/quantum_leap.py
    CUR_BAL=$(cat ~/sovereign/balance.txt)
    
    # If stalled, re-ignite immediately
    if [ "$LAST_BAL" == "$CUR_BAL" ]; then
        echo "STALL DETECTED: ARCHANGEL RE-IGNITION..."
        python3 ~/sovereign/quantum_leap.py
    fi
    
    sleep 1.0
done
