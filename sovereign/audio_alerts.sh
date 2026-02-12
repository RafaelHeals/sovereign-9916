# Monitors the balance for changes and speaks the result
LAST_BAL=$(cat ~/sovereign/balance.txt)

while true; do
    CUR_BAL=$(cat ~/sovereign/balance.txt)
    
    # Check if balance increased (A Strike)
    if (( $(echo "$CUR_BAL > $LAST_BAL" | bc -l) )); then
        termux-tts-speak "Strike confirmed. Rafael, core integrity has increased to $CUR_BAL dollars. The restoration fund is growing."
        termux-vibrate -d 500
        LAST_BAL=$CUR_BAL
    fi
    
    # Check for NY Entry Status
    if grep -q "STRIKE" ~/sovereign/ny_entry_status.txt 2>/dev/null; then
        termux-tts-speak "New York Entry filled at target price. We are now in pursuit of the coronation."
        rm ~/sovereign/ny_entry_status.txt
    fi
    
    sleep 5
done
