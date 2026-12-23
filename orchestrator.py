import json
import os

class AgentOrchestrator:
    """
    The System Kernel for BotLife. 
    Loads agent manifests and injects specific instructions into the LLM context.
    """
    def __init__(self, manifest_path='instruction/agents/manifest.json'):
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.manifest_path = os.path.join(self.base_path, manifest_path)
        
        with open(self.manifest_path, 'r') as f:
            self.manifest = json.load(f)
            
    def get_agent_prompt(self, agent_id):
        """Retrieves and reads the instruction file for a specific agent."""
        agent_info = next((a for a in self.manifest['agents'] if a['id'] == agent_id), None)
        if not agent_info:
            return f"Error: Agent '{agent_id}' not found in manifest."
            
        instruction_path = os.path.join(self.base_path, agent_info['path'])
        
        try:
            with open(instruction_path, 'r') as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: Instruction file for '{agent_id}' missing at {instruction_path}"

if __name__ == "__main__":
    # Quick verification test
    orchestrator = AgentOrchestrator()
    print("--- BotLife Orchestrator Initialized ---")
    print(f"Loaded {len(orchestrator.manifest['agents'])} agents.")
