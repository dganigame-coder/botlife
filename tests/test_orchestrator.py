import pytest
import os
from orchestrator import AgentOrchestrator

def test_orchestrator_initialization(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"agents": [{"id": "test", "path": "test.txt"}]}')
    orchestrator = AgentOrchestrator(manifest_path=str(manifest))
    assert "test" in orchestrator.list_agents()

def test_missing_agent_raises_error(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"agents": []}')
    orchestrator = AgentOrchestrator(manifest_path=str(manifest))
    with pytest.raises(ValueError):
        orchestrator.get_agent_prompt("non_existent")

def test_missing_instruction_file_raises_error(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text('{"agents": [{"id": "bad", "path": "missing.txt"}]}')
    orchestrator = AgentOrchestrator(manifest_path=str(manifest))
    with pytest.raises(FileNotFoundError):
        orchestrator.get_agent_prompt("bad")
