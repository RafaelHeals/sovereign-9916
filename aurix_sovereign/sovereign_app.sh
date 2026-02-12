#!/bin/bash
# --- RAFAEL: SOVEREIGN ALL-IN-ONE SYSTEM ---
GOLD='\033[38;5;214m'
RED='\033[0;31m'
NC='\033[0m'

clear
echo -e "${GOLD}==========================================${NC}"
echo -e "${GOLD}    RAFAEL: SUPREME OPULENCE TERMINAL     ${NC}"
echo -e "${GOLD}==========================================${NC}"
echo -n "ENTER SOVEREIGN ACCESS KEY (MMDDYYYY): "
read -s password
echo ""

# REPLACE '01281985' with your actual birthday below
if [ "$password" == "01281985" ]; then
    echo -e "${GOLD}ACCESS GRANTED. IGNITING PILLAR...${NC}"
    sleep 1
    # Check if engine is running, if not, start it
    if ! pgrep -f aurix_quantum.py > /dev/null; then
        nohup python3 -u ~/aurix_sovereign/aurix_quantum.py > ~/aurix_sovereign/trade_log.txt 2>&1 &
    fi
    # Launch the Gold Dashboard
    bash ~/aurix_sovereign/dashboard.sh
else
    echo -e "${RED}ACCESS DENIED: INCORRECT KEY.${NC}"
    exit 1
fi
