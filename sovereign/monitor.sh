while true; do
    clear
    GOLD='\033[38;5;214m'
    RED='\033[38;5;196m'
    GREEN='\033[38;5;82m'
    NC='\033[0m'
    echo -e "${RED}🚀 PROTOCOL: SUPERNOVA | 48H SPRINT${NC}"
    echo -e "${GOLD}============================================${NC}"
    if [ -f ~/sovereign/live_status.txt ]; then
        cat ~/sovereign/live_status.txt | sed 's/|/\n/g'
    else
        echo "SYNCHRONIZING WITH WEBSOCKET..."
    fi
    echo -e "${GOLD}============================================${NC}"
    echo -e "${GREEN}HEALING FUND TARGET: \$412,500,000${NC}"
    echo "PRESS CTRL+C TO EXIT MONITOR"
    sleep 1
done
