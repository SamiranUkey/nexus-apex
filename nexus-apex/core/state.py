import json
import os
from threading import Lock
from datetime import datetime

class Blackboard:
    """
    The Shared State (Blackboard) for Project Nexus Apex.
    Allows multiple agents to read and write project context in a synchronized manner.
    """
    def __init__(self, storage_path="nexus-apex/core/state.json"):
        self.storage_path = storage_path
        self.lock = Lock()
        self.state = self._load_state()

    def _load_state(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, 'r') as f:
                return json.load(f)
        return {
            "project_name": "Unknown",
            "current_goal": "",
            "status": "IDLE",
            "active_agent": None,
            "history": [],
            "artifacts": {},
            "wisdom_references": [],
            "last_updated": None
        }

    def update(self, key, value):
        with self.lock:
            self.state[key] = value
            self.state["last_updated"] = datetime.now().isoformat()
            self._save_state()

    def add_history(self, agent_name, action, result):
        with self.lock:
            entry = {
                "timestamp": datetime.now().isoformat(),
                "agent": agent_name,
                "action": action,
                "result": result
            }
            self.state["history"].append(entry)
            self._save_state()

    def get(self, key, default=None):
        with self.lock:
            return self.state.get(key, default)

    def _save_state(self):
        with open(self.storage_path, 'w') as f:
            json.dump(self.state, f, indent=4)

if __name__ == "__main__":
    # Quick test
    bb = Blackboard()
    bb.update("project_name", "Nexus Apex Initial Build")
    bb.add_history("System", "Init", "Blackboard created successfully")
    print("Blackboard initialized.")
