"""
Central configuration for the AI Portfolio research pipeline.

All project settings and paths should be defined here.
Other Python files should import values from this file instead
of hardcoding them.
"""

from pathlib import Path

# ==========================================================
# PROJECT PATHS
# ==========================================================

# Root of the GitHub repository
ROOT_DIR = Path(__file__).resolve().parents[2]

# Research directory
RESEARCH_DIR = ROOT_DIR / "research"

# Input folders
YOUTUBE_DIR = RESEARCH_DIR / "youtube-transcripts"
LINKEDIN_DIR = RESEARCH_DIR / "linkedin-posts"

# Output folder
EXPERT_SUMMARIES_DIR = RESEARCH_DIR / "expert-summaries"

# Prompt folder
PROMPTS_DIR = RESEARCH_DIR / "prompts"

# Prompt files
EXTRACT_PROMPT = PROMPTS_DIR / "extract_prompt.txt"
SYNTHESIZE_PROMPT = PROMPTS_DIR / "synthesize_prompt.txt"

# Master synthesis prompt
MASTER_PLAYBOOK_PROMPT = PROMPTS_DIR / "master_playbook_prompt.txt"

# AI-generated playbook (used as the basis for editorial refinement)
MASTER_PLAYBOOK = RESEARCH_DIR / "ai_generated_playbook.md"

# ==========================================================
# GEMINI SETTINGS
# ==========================================================

# Gemini model to use throughout the project
MODEL_NAME = "models/gemini-3.5-flash-lite"

# Low temperature for consistent knowledge extraction
TEMPERATURE = 0.2