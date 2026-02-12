#!/bin/bash
# RAFAEL: SOVEREIGN SECURITY LAYER
GOLD='\033[38;5;214m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GOLD}========================================${NC}"
echo -e "${GOLD}       SOVEREIGN VAULT SECURITY        ${NC}"
echo -e "${GOLD}========================================${NC}"
read -p "SECURITY QUESTION: What do unicorns poop? " answer
if [[ "$answer" == "rainbows" ]]; then
    echo -e "${GOLD}ACCESS GRANTED. ENTERING HEADQUARTERS...${NC}"
    cd ~/sovereign
    bash view_pillar.sh
else
    echo -e "${RED}ACCESS DENIED. PROTOCOL TERMINATED.${NC}"
    exit 1
fi
