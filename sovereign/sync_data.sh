while true; do
    BALANCE=$(cat ~/sovereign/balance.txt 2>/dev/null || echo "27.07")
    STATUS=$(cat ~/sovereign/status.txt 2>/dev/null || echo "HUNTING")
    echo "{\"balance\": $BALANCE, \"status\": \"$STATUS\"}" > ~/sovereign/data.json
    sleep 0.5
done
