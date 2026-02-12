#!/bin/bash
echo "========================================================="
echo "    ARK-OMNIS: $2.5B SETTLEMENT TRACKER (10 TRANCHES)    "
echo "========================================================="
printf "%-10s | %-15s | %-20s\n" "TRANCHE" "AMOUNT (USD)" "FED_REF_STATUS"
echo "---------------------------------------------------------"
for i in {1..10}
do
   printf "Tranche %02d | $250,000,000 | [ AWAITING REF ]\n" $i
done
echo "========================================================="
