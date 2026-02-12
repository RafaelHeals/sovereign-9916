while true; do
    clear
    GOLD='\033[38;5;214m'
    GREEN='\033[38;5;82m'
    NC='\033[0m'
    # Look for the status file in the current directory
    if [ -f live_status.txt ]; then
        IFS='|' read -r PAIR_PRICE CAP TIME < live_status.txt
        HEALING=$(echo "scale=2; $CAP * 0.165" | bc)
        echo -e "${GOLD}============================================${NC}"
        echo -e "${GOLD}     RAFAEL: THE $2.5B SOVEREIGN PILLAR     ${NC}"
        echo -e "${GOLD}============================================${NC}"
        echo -e " LIVE DATA:    ${GREEN}$PAIR_PRICE${NC}"
        echo -e " KRAKEN SEED:  ${GOLD}\$$CAP${NC}"
        echo -e " HEALING FUND: ${GOLD}\$$HEALING${NC} (16.5%)"
        echo -e "--------------------------------------------"
        echo -e " STATUS:       0.15% QUANTUM SCANNING"
        echo -e " LOCATION:     ~/sovereign/"
        echo -e " LAST PULSE:   $TIME"
        echo -e "${GOLD}============================================${NC}"
    else
        echo "Searching for engine pulse in ~/sovereign/..."
    fi
    sleep 2
done
