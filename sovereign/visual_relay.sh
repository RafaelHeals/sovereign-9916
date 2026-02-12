while true; do
    if grep -q "STRIKE" ~/sovereign/live_status.txt; then
        termux-brightness 255
        termux-vibrate -d 500
        sleep 1
        termux-brightness 10
    fi
    sleep 5
done
