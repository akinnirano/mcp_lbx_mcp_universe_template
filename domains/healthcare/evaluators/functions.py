"""Evaluation functions for healthcare domain using FastMCP."""

from typing import Any

from typing import Any
from lbx_cli.mcpuniverse.evaluator.functions import compare_func  # MCP Universe autodiscovery decorator

@compare_func("llm_as_a_judge")
def llm_as_a_judge(question: str, correct_answer: str, agent_response: Any, **kwargs) -> bool:
    """
    Evaluate agent response using LLM-based judgment.

    Args:
        question: Original task question
        correct_answer: Expected correct answer
        agent_response: Agent's actual response
        **kwargs: Additional parameters

    Returns:
        bool: True if response is acceptable
    """
    # Placeholder LLM evaluation
    print(f"LLM Judge | Question: {question} | Expected: {correct_answer} | Response: {agent_response}")
    return agent_response == correct_answer


@compare_func("exact_match")
def exact_match(actual: Any, expected: Any) -> bool:
    print(f"Exact Match Evaluation | Actual: {actual} | Expected: {expected}")
    return actual == expected
