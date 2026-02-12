import os, subprocess

def trigger_milestone_alert(current_cap):
    # Every $1,000 growth generates a Sovereign Chime
    if current_cap % 1000 < 5: 
        os.system("termux-tts-speak 'Milestone Reached Rafael. The Pillar grows.'")
    
    # AUTO-DELEVERAGE SAFETY: Pivot at $100M
    if current_cap >= 100000000:
        return 2 # Drop to 2x Leverage for the final run
    return 5 # Stay at 5x for velocity
