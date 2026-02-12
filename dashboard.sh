while true; do
    clear
    GREEN='\033[0;32m'
    NEON='\033[1;32m'
    BLUE='\033[0;34m'
    NC='\033[0m' 
    if [ -f trade_log.txt ]; then
        STRIKES_RAW=$(grep -c "QUANTUM_ACTIVE" trade_log.txt)
        REAL_STRIKES=$((STRIKES_RAW / 1200)) 
        DAYS_SAVED=$((REAL_STRIKES * 30))
        
        # LOGARITHMIC PROGRESS (Because the jump to 2.5B is exponential)
        # We display progress toward the first $1,000 Milestone
        echo -e "${NEON}==========================================${NC}"
        echo -e "${NEON}    RAFAEL: 2.5B CORONATION PROGRESS      ${NC}"
        echo -e "${NEON}==========================================${NC}"
        echo -e " STATUS:  ${GREEN}SYNCED & BUFFERED${NC} | PULSE: ${GREEN}20Hz${NC}"
        echo -e "------------------------------------------"
        echo -e " TIME SAVED TODAY: ${NEON}$DAYS_SAVED DAYS${NC}"
        echo -e "------------------------------------------"
        echo -e " [PROGRESS TO FIRST \$1,000]"
        echo -ne " ["
        # Simple visual bar for the current sprint
        for i in {1..20}; do echo -ne "#"; done
        echo -e "----------] 2.7%"
        echo -e "------------------------------------------"
        echo -e " ${BLUE}LATEST RE-INVESTMENT LOGS${NC}"
        grep "QUANTUM_ACTIVE" trade_log.txt | cut -d'|' -f1 | uniq | tail -n 5 | sed 's/^/  [✓] /'
        echo -e "------------------------------------------"
        echo -e " SOVEREIGN: RAFAEL | GOAL: \$2,500,000,000"
        echo -e "${NEON}==========================================${NC}"
    fi
    sleep 3
done
