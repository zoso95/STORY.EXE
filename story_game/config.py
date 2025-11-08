"""
Configuration file for Story Weaver game
"""

import os

# API Configuration
# Read from environment variable, fallback to placeholder
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
if not ANTHROPIC_API_KEY:
    print("WARNING: ANTHROPIC_API_KEY not set. Please set it via environment variable.")
    print("Example: export ANTHROPIC_API_KEY='your-key-here'")

MODEL = "claude-sonnet-4-20250514"

# Generation settings
MAX_SCENE_TOKENS = 1000
TEMPERATURE = 0.7

# Directory structure
SAVES_DIR = "saves/"
TEMPLATES_DIR = "story_templates/"

# Game settings
SCENE_MIN_WORDS = 300
SCENE_MAX_WORDS = 500
MIN_CHOICES_PER_NODE = 2
MAX_CHOICES_PER_NODE = 4

# Auto-save after every choice
AUTO_SAVE = True
