while true; do
    TIMESTAMP=$(date "+%Y-%m-%d %H:%00")
    if [ -f ~/sovereign/live_status.txt ]; then
        BALANCE=$(grep -oP '\$[0-9.]+' ~/sovereign/live_status.txt)
        echo "$TIMESTAMP | BALANCE: $BALANCE | STATUS: SPRINTING" >> ~/sovereign/coronation_log.txt
    fi
    sleep 3600
done
