import os

def tighten_threshold():
    # Previous Threshold: 0.02% | New Aggressive Threshold: 0.01%
    NEW_THRESHOLD = 0.0001 
    
    print(f"RAFAEL: THRESHOLD TIGHTENED TO {NEW_THRESHOLD*100}%")
    
    # We update the engine's config file
    with open('engine_config.txt', 'w') as f:
        f.write(f"STRIKE_GAP={NEW_THRESHOLD}\nMODE=AGGRESSIVE_SCALP\nLEVERAGE=5X")
        
    # Pulse the status to the Dashboard
    with open('status.txt', 'w') as f:
        f.write("AGGRESSIVE_HUNTING")

if __name__ == "__main__":
    tighten_threshold()
