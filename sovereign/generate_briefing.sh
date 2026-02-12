echo "===========================================" > /sdcard/Download/Monday_Morning_Briefing.txt
echo "RAFAEL: SOVEREIGN SPRINT STATUS REPORT" >> /sdcard/Download/Monday_Morning_Briefing.txt
echo "GENERATED: $(date)" >> /sdcard/Download/Monday_Morning_Briefing.txt
echo "===========================================" >> /sdcard/Download/Monday_Morning_Briefing.txt
echo "1. OVERNIGHT GROWTH:" >> /sdcard/Download/Monday_Morning_Briefing.txt
tail -n 10 ~/sovereign/coronation_log.txt >> /sdcard/Download/Monday_Morning_Briefing.txt
echo "" >> /sdcard/Download/Monday_Morning_Briefing.txt
echo "2. HEALING FUND STATUS (16.5%):" >> /sdcard/Download/Monday_Morning_Briefing.txt
# Math logic to calculate reserve based on last balance
echo "Calculating... check live app for exact figures." >> /sdcard/Download/Monday_Morning_Briefing.txt
echo "===========================================" >> /sdcard/Download/Monday_Morning_Briefing.txt
