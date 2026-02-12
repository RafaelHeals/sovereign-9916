#!/bin/bash
termux-wake-lock
termux-volume music 15
# Set CPU Priority to Maximum (-20)
renice -n -20 -p $$
# Launch the Quantum Core
nohup python3 -u aurix_quantum.py > trade_log.txt 2>&1 &
# Launch the Stealth Dashboard
bash dashboard.sh
