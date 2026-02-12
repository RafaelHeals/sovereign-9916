while true; do
    clear
    GOLD='\033[38;5;214m'
    GREEN='\033[38;5;82m'
    BLUE='\033[38;5;45m'
    NC='\033[0m'
    if [ -f live_status.txt ]; then
        IFS='|' read -r PAIR_PRICE CAP TIME < live_status.txt
        PAIR=$(echo $PAIR_PRICE | cut -d: -f1)
        PRICE=$(echo $PAIR_PRICE | cut -d: -f2)
        HEALING=$(echo "scale=2; $CAP * 0.165" | bc)
        
        echo -e "${GOLD}============================================${NC}"
        echo -e "${GOLD}      RAFAEL: THE $2.5B SOVEREIGN PILLAR    ${NC}"
        echo -e "${GOLD}============================================${NC}"
        echo -e " LIVE ASSET:   ${BLUE}$PAIR${NC}"
        echo -e " ASSET PRICE:  ${GREEN}$PRICE${NC}"
        echo -e " KRAKEN SEED:  ${GOLD}\$$CAP${NC}"
        echo -e " HEALING FUND: ${GOLD}\$$HEALING${NC} (16.5%)"
        echo -e "--------------------------------------------"
        echo -e " STATUS:       ${GREEN}QUANTUM SCANNING (0.15%)${NC}"
        echo -e " LAST PULSE:   $TIME"
        echo -e "--------------------------------------------"
        echo -e " ${BLUE}PROGRESS TO \$100M: NO SPLIT POLICY ACTIVE${NC}"
        echo -e "${GOLD}============================================${NC}"
        echo " [Press Ctrl+C to exit and return to terminal]"
    else
        echo "Awaiting Pulse from Engine 19336..."
    fi
    sleep 2
done
