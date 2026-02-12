
#!/bin/bash
echo "=== ETHEREAL ARKDYNasty SYSTEM SETUP ==="
echo "TIMESTAMP: $(date)"
echo "Initializing Sovereign Dashboard Environment..."

# Define working directory
mkdir -p ~/EtherealArkDynasty/Office
cd ~/EtherealArkDynasty/Office

# Unzip latest ARKSENTIA package
unzip -o /sdcard/Download/ARKSENTIA_TRANSFER_PACKAGE_NEXT_AI.zip -d .

# Launch Dashboard in Offline Mode
echo "Launching Sovereign Dashboard in offline mode..."
python3 start_dashboard.py --mode offline &

# Reminder about password
echo "REMINDER: System is protected with passcode 'rainbows'."

# Final log
echo "=== SETUP COMPLETE ==="
