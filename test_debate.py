import pytest
from debate import run_debate

class MockAgentA:
    def generate(self, history) -> str:
        return "I think we should do it!"

class MockAgentB:
    def generate(self, history) -> str:
        return "It's too dangerous!"

class MockAgentC:
    def generate(self, history) -> str:
        # C checks if the history contains the exact number of expected turns
        # 1 user + (2 rounds * 2 agents) = 5 messages before C is called.
        if len(history) != 5:
            return f"Error: Expected 5 messages in history, but found {len(history)}"
        
        # Check order
        if history[1]["role"] != "Agent A" or history[2]["role"] != "Agent B":
            return "Error: Agents did not speak in the correct A -> B order"
            
        return "Final Verdict: We will proceed with caution."

def test_multi_agent_orchestration():
    mock_a = MockAgentA()
    mock_b = MockAgentB()
    mock_c = MockAgentC()
    
    verdict = run_debate(
        topic="Migrate monolith to microservices",
        agent_a_gen=mock_a.generate,
        agent_b_gen=mock_b.generate,
        agent_c_gen=mock_c.generate,
        rounds=2
    )
    
    assert "Error" not in verdict, verdict
    assert verdict == "Final Verdict: We will proceed with caution.", "Agent C did not return the expected verdict."
