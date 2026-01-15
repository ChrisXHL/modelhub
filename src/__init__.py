#!/usr/bin/env python3
"""
AgentCompass - AI Agent Supervisor & Guide

A multi-terminal AI monitoring assistant that supervises and guides
other AI coding agents (like OpenCode, Cursor, etc.) to ensure
high-quality, goal-oriented development.

Usage:
    python -m agentcompass.main [--terminal iterm2|tmux|windows]

For full documentation, visit: https://agentcompass.ai
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__license__ = "MIT"

from .terminal_adapter import detect_terminal, TerminalAdapter
from .modern_input import ModernInput
from .deepseek_client import DeepSeekClient

__all__ = [
    "detect_terminal",
    "TerminalAdapter", 
    "ModernInput",
    "DeepSeekClient",
    "__version__",
]
