import time
import threading
from typing import List
from nexus_apex.core.orchestrator import NexusOrchestrator

class BackgroundCycleManager:
    """
    The 'Ghost' of Project Nexus Apex.
    Runs a continuous loop in the background to reflect on progress and suggest optimizations.
    """
    def __init__(self, orchestrator: NexusOrchestrator, interval=3600):
        self.nexus = orchestrator
        self.interval = interval # Default 1 hour
        self.running = False
        self.thread = None

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._cycle_loop, daemon=True)
        self.thread.start()
        print("👻 Background Cycle Manager started. Nexus Apex is now thinking proactively...")

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join()

    def _cycle_loop(self):
        while self.running:
            try:
                self._perform_internal_reflection()
            except Exception as e:
                print(f"Ghost Error: {str(e)}")
            
            time.sleep(self.interval)

    def _perform_internal_reflection(self):
        """
        The reflection phase.
        The agent analyzes its own state and suggests improvements.
        """
        print("\n[Ghost] 👻 Initiating Internal Reflection Cycle...")
        
        state = self.nexus.bb.get("state") or "No state found."
        goal = self.nexus.bb.get("current_goal") or "No current goal."
        
        reflection_prompt = (
            f"You are the Apex Reflection Entity. \n"
            f"Current Goal: {goal}\n"
            f"Current System State: {state}\n"
            f"Analyze the current progress. Are there bottlenecks? "
            f"Is there a more efficient way to achieve the goal? "
            f"Suggest one specific optimization for the Conductor to implement."
        )
        
        # We summon the Conductor for the reflection analysis
        suggestion = self.nexus.summon("conductor", reflection_prompt, task_type="orchestration")
        
        # Log the suggestion back to the blackboard for the user to see
        self.nexus.bb.update("last_proactive_suggestion", {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "suggestion": suggestion
        })
        
        print("[Ghost] Reflection complete. Suggestion logged to Blackboard. 💤")

if __name__ == "__main__":
    # Simulation
    nexus = NexusOrchestrator()
    ghost = BackgroundCycleManager(nexus, interval=10) # 10s for test
    ghost.start()
    time.sleep(25)
    ghost.stop()
