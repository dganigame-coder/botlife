import json
import os

class InstructionGenerator:
    def __init__(self, manifest_path="instruction/agents/manifest.json"):
        self.manifest_path = manifest_path

    def create_agent(self, name, instructions):
        file_path = f"instruction/agents/{name.lower()}.md"
        
        # 1. Write the instruction file
        with open(file_path, 'w') as f:
            f.write(instructions)
        
        # 2. Update manifest dictionary
        with open(self.manifest_path, 'r+') as f:
            data = json.load(f)
            data['agents'][name.lower()] = file_path
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()
        
        return f"Agent '{name}' registered at {file_path}"
