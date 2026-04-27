import json
import uuid
from typing import List, Dict, Any, Optional
from nexus_apex.core.state import Blackboard
from nexus_apex.core.router import ModelRouter
from nexus_apex.agents.agent_base import ApexAgent
from nexus_apex.tools.dispatcher import ToolDispatcher
from nexus_apex.wisdom.wisdom_base import WisdomBase

class NexusOrchestrator:
    """
    The Heart of Nexus Apex.
    Manages the Dynamic Graph of agents, handles the summoning protocol,
    and coordinates tool execution.
    """
    def __init__(self):
        self.bb = Blackboard()
        self.router = ModelRouter()
        self.dispatcher = ToolDispatcher()
        self.wisdom = WisdomBase()
        self.agents: Dict[str, ApexAgent] = {}
        self._initialize_hive()

    def _initialize_hive(self):
        """Spawns all defined personas into the hive."""
        with open("nexus-apex/agents/personas.json", 'r') as f:
            personas = json.load(f)
        
        for pid in personas:
            self.agents[pid] = ApexAgent(pid, self.router, self.bb)
        print(f"Hive initialized with {len(self.agents)} specialized agents. 🐝")

    def summon(self, agent_id: str, prompt: str, task_type: str = "general", tags: List[str] = []) -> str:
        """
        The Summoning Protocol with Wisdom Injection.
        """
        if agent_id not in self.agents:
            return f"Error: Agent {agent_id} does not exist in the hive."
        
        # Inject relevant wisdom into the prompt
        relevant_wisdom = self.wisdom.query_wisdom(tags)
        wisdom_context = ""
        if relevant_wisdom["pitfalls"]:
            wisdom_context += "\n⚠️ AVOID THESE PITFALLS:\n" + json.dumps(relevant_wisdom["pitfalls"], indent=2)
        if relevant_wisdom["best_practices"]:
            wisdom_context += "\n✅ USE THESE BEST PRACTICES:\n" + json.dumps(relevant_wisdom["best_practices"], indent=2)
            
        enhanced_prompt = f"{prompt}\n\n{wisdom_context}"
        
        agent = self.agents[agent_id]
        print(f"[Summon] ➡️ {agent.persona['name']} is now active...")
        
        return agent.act(enhanced_prompt, task_type=task_type)

    def run_task(self, user_goal: str):
        """
        The Main Execution Loop.
        Implements the Dynamic Graph flow.
        """
        self.bb.update("current_goal", user_goal)
        self.bb.update("status", "PROCESSING")
        
        # Step 1: Conductor analyzes the goal and creates a roadmap
        print("\n--- Phase: Orchestration ---")
        roadmap_prompt = f"User Goal: {user_goal}\nAnalyze this goal and determine which agents need to be summoned in what order. Provide a structured list of steps."
        roadmap = self.summon("conductor", roadmap_prompt, task_type="orchestration")
        print(f"Roadmap Generated:\n{roadmap}")
        
        self.bb.update("roadmap", roadmap)
        
        # In a full implementation, the Conductor would output a JSON plan 
        # which the orchestrator would then iterate through.
        # For the MVP, we simulate the first few steps of the graph.
        
        return roadmap

if __name__ == "__main__":
    nexus = NexusOrchestrator()
    result = nexus.run_task("Create a secure Python script to monitor BTC price and send a Telegram alert if it drops 5%.")
    print("\nTask Loop Completed.")
