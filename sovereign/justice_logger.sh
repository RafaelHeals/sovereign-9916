# Creates a live ledger for the Justice Panel
LEDGER="/sdcard/Download/Divine_Justice_Ledger.txt"
echo "[AURIX ENGINE - RECOVERY LOG]" > $LEDGER
echo "JURISDICTION: ARKDYNASTY ETHEREAL" >> $LEDGER
echo "-------------------------------------------" >> $LEDGER

# Every time a trade happens, append to this file
tail -f ~/sovereign/coronation_log.txt | while read line; do
    echo "$(date): RECOVERY ACTION - $line" >> $LEDGER
done
