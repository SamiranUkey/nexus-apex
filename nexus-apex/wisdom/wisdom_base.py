import json
import os
from datetime import datetime
from typing import List, Dict, Any, Optional

class WisdomBase:
    """
    The Recursive Learning Layer for Project Nexus Apex.
    Stores 'Pitfalls' (mistakes to avoid) and 'Best Practices' (proven wins).
    """
    def __init__(self, storage_path="nexus-apex/wisdom/wisdom_database.json"):
        self.storage_path = storage_path
        self.wisdom = self._load_wisdom()

    def _load_wisdom(self) -> Dict[str, Any]:
        if os.path.exists(self.storage_path):
            with open(self.storage_path, 'r') as f:
                return json.load(f)
        return {
            "pitfalls": [], # Mistakes to avoid
            "best_practices": [], # Proven methods
            "version": "1.0",
            "last_evolution": None
        }

    def record_pitfall(self, task_id: str, error: str, correction: str, tags: List[str]):
        """Records a failure and the corresponding fix."""
        pitfall = {
            "id": f"PIT-{len(self.wisdom['pitfalls']) + 1}",
            "timestamp": datetime.now().isoformat(),
            "task_id": task_id,
            "error": error,
            "correction": correction,
            "tags": tags
        }
        self.wisdom["pitfalls"].append(pitfall)
        self.wisdom["last_evolution"] = datetime.now().isoformat()
        self._save_wisdom()
        return pitfall["id"]

    def record_best_practice(self, title: str, method: str, tags: List[str]):
        """Records a highly efficient way of doing something."""
        practice = {
            "id": f"WIN-{len(self.wisdom['best_practices']) + 1}",
            "timestamp": datetime.now().isoformat(),
            "title": title,
            "method": method,
            "tags": tags
        }
        self.wisdom["best_practices"].append(practice)
        self.wisdom["last_evolution"] = datetime.now().isoformat()
        self._save_wisdom()
        return practice["id"]

    def query_wisdom(self, tags: List[str]) -> Dict[str, List[Any]]:
        """Returns relevant pitfalls and best practices based on tags."""
        relevant_pitfalls = [p for p in self.wisdom["pitfalls"] if any(t in p["tags"] for t in tags)]
        relevant_wins = [w for w in self.wisdom["best_practices"] if any(t in w["tags"] for t in tags)]
        
        return {
            "pitfalls": relevant_pitfalls,
            "best_practices": relevant_wins
        }

    def _save_wisdom(self):
        with open(self.storage_path, 'w') as f:
            json.dump(self.wisdom, f, indent=4)

if __name__ == "__main__":
    wb = WisdomBase()
    wb.record_pitfall("T-001", "Used deprecated API", "Update to v2.0", ["api", "python"])
    wb.record_best_practice("Fast I/O", "Use aiofiles for async writes", ["performance", "io"])
    print(f"Wisdom database updated. Total pitfalls: {len(wb.wisdom['pitfalls'])}")
