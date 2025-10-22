"""Evaluation functions for healthcare domain."""

from typing import Any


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
    # Implement LLM-as-a-judge evaluation
    # This typically involves calling an LLM to judge the response
    pass


def exact_match(expected: str, actual: Any, **kwargs) -> bool:
    """
    Simple exact match evaluation.

    Args:
        expected: Expected value
        actual: Actual value
        **kwargs: Additional parameters

    Returns:
        bool: True if values match
    """
    if isinstance(actual, dict):
        actual = actual.get("answer", str(actual))

    return str(expected).strip().lower() == str(actual).strip().lower()
