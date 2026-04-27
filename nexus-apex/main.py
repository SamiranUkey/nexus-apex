import sys
import os
import time

# Ensure the nexus-apex directory is in the python path for imports
sys.path.append(os.getcwd())

from nexus_apex.core.orchestrator import NexusOrchestrator
from nexus_apex.core.ghost import BackgroundCycleManager

def main():
    print("🌌 Project Nexus Apex: Full System Ignition...")
    
    # Initialize the Orchestrator (The Master Brain)
    nexus = NexusOrchestrator()
    
    # Initialize the Ghost (The Proactive Soul)
    ghost = BackgroundCycleManager(nexus, interval=3600)
    ghost.start()
    
    # Define a complex real-world task
    goal = "Develop a high-performance crypto-arbitrage scanner that checks BTC prices across 3 exchanges and logs opportunities to a CSV file."
    
    print(f"\n🚀 Target Goal: {goal}")
    print("="*60)
    
    # Start the Dynamic Graph execution
    final_roadmap = nexus.run_task(goal)
    
    print("="*60)
    print("\nNexus Apex is now operational. The Hive is ready to execute.")
    print("The Ghost is running in the background. Proactive optimizations are active. 👻")

if __name__ == "__main__":
    main()
