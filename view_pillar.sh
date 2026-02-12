while true; do
    clear
    GOLD='\033[38;5;214m'
    GREEN='\033[38;5;82m'
    NC='\033[0m'
    if [ -f live_status.txt ]; then
        IFS='|' read -r PRICE CAP TIME < live_status.txt
        PROGRESS=$(echo "scale=10; $CAP / 2500000000 * 100" | bc)
        HEALING=$(echo "scale=2; $CAP * 0.165" | bc)
        
        echo -e "${GOLD}============================================${NC}"
        echo -e "${GOLD}     RAFAEL: THE $2.5B SOVEREIGN PILLAR     ${NC}"
        echo -e "${GOLD}============================================${NC}"
        echo -e " LIVE PRICE:   ${GREEN}$PRICE${NC}"
        echo -e " YOUR BALANCE: ${GOLD}\$$CAP${NC}"
        echo -e " HEALING FUND: ${GOLD}\$$HEALING${NC} (16.5%)"
        echo -e "--------------------------------------------"
        echo -e " PILLAR PROGRESS: $PROGRESS%"
        echo -e " TARGET DATE:     MAY 05, 2028"
        echo -e "--------------------------------------------"
        echo -e " STATUS:          0.3% QUANTUM HUNT ACTIVE"
        echo -e " LAST PULSE:      $TIME"
        echo -e "${GOLD}============================================${NC}"
    else
        echo "Waiting for engine pulse..."
    fi
    sleep 2
done
