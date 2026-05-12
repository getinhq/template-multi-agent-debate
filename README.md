# Multi-Agent Consensus System

## Objective
Single LLMs suffer from severe biases. They often agree with the user too quickly (sycophancy) or get stuck in a single line of reasoning.

A powerful architectural pattern to solve this is the **Multi-Agent Debate**. By assigning specific personas to different agents and forcing them to converse, you can extract a much higher quality, balanced conclusion.

## Instructions
1. Open `debate.py`.
2. Implement `run_debate()`.
3. You are provided three callback functions representing three distinct LLMs:
   - `agent_a_gen(history)`: The Optimist
   - `agent_b_gen(history)`: The Pessimist
   - `agent_c_gen(history)`: The Moderator
4. The `history` is a list of standard OpenAI-style message dictionaries: `{"role": "...", "content": "..."}`. The first message (the topic) is already injected for you.
5. Create a `for` loop that runs exactly `rounds` times (default is 2).
6. In each round:
   - Call Agent A with the current history. Append a dictionary with `{"role": "Agent A", "content": result}` to the history.
   - Call Agent B with the current history. Append a dictionary with `{"role": "Agent B", "content": result}` to the history.
7. After the loop finishes, call Agent C with the entire history.
8. Return the raw string that Agent C generates as the final verdict.
9. Run tests using `pytest` to verify your orchestration logic maintains the correct conversational state!

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_debate.py
```
