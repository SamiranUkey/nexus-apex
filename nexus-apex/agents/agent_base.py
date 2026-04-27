import json
from nexus_apex.core.router import ModelRouter
from nexus_apex.core.state import Blackboard

class ApexAgent:
    """
    Base class for all Nexus Apex agents.
    Provides the bridge between the agent's persona and the system core.
    """
    def __init__(self, persona_id, router: ModelRouter, blackboard: Blackboard):
        self.persona_id = persona_id
        self.router = router
        self.blackboard = blackboard
        self.persona = self._load_persona()

    def _load_persona(self):
        with open("nexus-apex/agents/personas.json", 'r') as f:
            personas = json.load(f)
        return personas.get(self.persona_id)

    def act(self, prompt: str, task_type: str = "general"):
        # Log the action to the blackboard
        self.blackboard.add_history(
            self.persona["name"], 
            f"Processing {task_type} task", 
            f"Prompt: {prompt[:100]}..."
        )

        # Construct the full prompt
        full_system_prompt = f"{self.persona['system_prompt']}\nYour current project state is: {self.blackboard.state}"
        
        # Call the model router
        response = self.router.call_llm(
            task_type=task_type,
            prompt=prompt,
            system_prompt=full_system_prompt
        )

        # Log the result
        self.blackboard.add_history(
            self.persona["name"], 
            f"Completed {task_type} task", 
            response
        )

        return response

if __name__ == "__main__":
    # This is just a placeholder for structure; imports will be handled by the orchestrator.
    pass
