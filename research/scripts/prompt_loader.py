"""
Loads prompt templates from the prompts folder.

This allows prompts to be edited without changing any Python code.
"""

from pathlib import Path


def load_prompt(prompt_path: Path) -> str:
    """
    Load a prompt template from a text file.

    Args:
        prompt_path: Path to the prompt file.

    Returns:
        Prompt as a string.
    """

    with open(prompt_path, "r", encoding="utf-8") as file:
        return file.read().strip()