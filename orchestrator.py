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
        self._cache = {}
        
        with open(self.manifest_path, 'r') as f:
            self.manifest = json.load(f)
            
    def list_agents(self):
        """Returns a list of all available agent IDs."""
        return [a['id'] for a in self.manifest.get('agents', [])]

    def get_agent_prompt(self, agent_id):
        """Retrieves and caches the instruction file for a specific agent."""
        if agent_id in self._cache:
            return self._cache[agent_id]

        agent_info = next((a for a in self.manifest.get('agents', []) if a['id'] == agent_id), None)
        if not agent_info:
            return f"Error: Agent '{agent_id}' not found."
            
        instruction_path = os.path.join(self.base_path, agent_info['path'])
        
        try:
            with open(instruction_path, 'r') as f:
                prompt = f.read()
                self._cache[agent_id] = prompt
                return prompt
        except Exception as e:
            return f"Error: Could not load instruction file for '{agent_id}': {str(e)}"

if __name__ == "__main__":
    # Quick verification test
    orchestrator = AgentOrchestrator()
    print("--- BotLife Orchestrator Initialized ---")
    print(f"Loaded {len(orchestrator.manifest['agents'])} agents.")
