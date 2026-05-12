from typing import Callable, List, Dict

def run_debate(
    topic: str,
    agent_a_gen: Callable[[List[Dict[str, str]]], str],
    agent_b_gen: Callable[[List[Dict[str, str]]], str],
    agent_c_gen: Callable[[List[Dict[str, str]]], str],
    rounds: int = 2
) -> str:
    """
    Orchestrates a debate between Agent A (Optimist) and Agent B (Pessimist).
    Then, Agent C (Moderator) provides the final verdict.
    
    The history format is a standard list of message dicts:
    [
        {"role": "user", "content": "The topic is: ..."},
        {"role": "Agent A", "content": "..."},
        {"role": "Agent B", "content": "..."}
    ]
    
    1. Initialize the history with the topic.
    2. For 'rounds' iterations:
       - Call Agent A with the history. Append its response to the history.
       - Call Agent B with the history. Append its response to the history.
    3. Call Agent C with the full history.
    4. Return Agent C's final string response.
    """
    history = [{"role": "user", "content": f"The topic is: {topic}"}]
    
    # TODO: Implement the Multi-Agent Orchestration loop
    pass
