import json
import os

class AgentOrchestrator:
    def __init__(self, manifest_path):
        self.manifest_path = manifest_path
        self._cache = {}
        self.agents = self._load_manifest()

    def _load_manifest(self):
        if not os.path.exists(self.manifest_path):
            raise FileNotFoundError(f"Manifest not found at {self.manifest_path}")
        with open(self.manifest_path, 'r') as f:
            return {a['id']: a['path'] for a in json.load(f).get('agents', [])}

    def list_agents(self):
        return list(self.agents.keys())

    def get_agent_prompt(self, agent_id):
        if agent_id not in self.agents:
            raise ValueError(f"Agent '{agent_id}' not found in manifest.")
        
        if agent_id not in self._cache:
            path = self.agents[agent_id]
            if not os.path.exists(path):
                raise FileNotFoundError(f"Instruction file for '{agent_id}' missing at {path}")
            with open(path, 'r') as f:
                self._cache[agent_id] = f.read()
        
        return self._cache[agent_id]
