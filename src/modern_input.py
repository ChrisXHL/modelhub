#!/usr/bin/env python3
"""
Modern OpenCode-style Input Interface
Similar to OpenCode's modern input interface
"""
import os
import sys
from typing import Tuple, Optional

# ANSI color codes
COLORS = {
    'reset': '\033[0m',
    'bold': '\033[1m',
    'dim': '\033[2m',
    'blue': '\033[94m',
    'cyan': '\033[96m',
    'green': '\033[92m',
    'yellow': '\033[93m',
    'gray': '\033[90m',
    'white': '\033[97m',
}


class ModernInput:
    """Modern input box interface."""
    
    def __init__(self):
        pass
    
    def clear_screen(self):
        """Clear screen."""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def get_terminal_width(self) -> int:
        """Get terminal width."""
        try:
            return os.get_terminal_size().columns
        except (OSError, ValueError):
            return 80
    
    def print_header(self):
        """Print AgentCompass header."""
        c = COLORS
        
        print(f"\n{c['blue']}{'='*60}{c['reset']}")
        print(f"{c['blue']}🧭 AgentCompass{c['reset']} - AI Agent Supervisor")
        print(f"{c['dim']}The intelligent guide for your AI coding assistant{c['reset']}")
        print(f"{c['blue']}{'='*60}{c['reset']}\n")
    
    def print_examples(self):
        """Print example goals."""
        c = COLORS
        
        examples = [
            "1. Build a snake game with clean code and comments",
            "2. Refactor existing code for better readability",
            "3. Fix bugs and add unit tests",
            "4. Design a RESTful API with user authentication"
        ]
        
        print(f"{c['dim']}Example goals:{c['reset']}\n")
        for example in examples:
            print(f"  {c['gray']}•{c['reset']} {example}")
        print()
    
    def get_user_input(self) -> Tuple[str, str]:
        """Get user input (mode + goal)."""
        self.clear_screen()
        c = COLORS
        
        self.print_header()
        
        # 1. Select mode
        print(f"{c['blue']}Select operating mode:{c['reset']}\n")
        print(f"  1. {c['green']}🧠 Guidance Mode{c['reset']} (Advice only, no code)")
        print(f"  2. {c['yellow']}⚡ Execution Mode{c['reset']} (Executable code and commands)")
        
        mode_map = {'1': 'guidance', '2': 'execution'}
        mode_name_map = {'guidance': 'Guidance Mode', 'execution': 'Execution Mode'}
        
        mode = 'guidance'  # Default
        while True:
            print(f"\n{c['blue']}Enter choice [1/2]: {c['reset']}", end='')
            try:
                choice = input().strip()
                if not choice:  # Default
                    break
                if choice in mode_map:
                    mode = mode_map[choice]
                    break
            except KeyboardInterrupt:
                print(f"\n{c['yellow']}Cancelled{c['reset']}")
                sys.exit(0)
        
        # 2. Input goal
        self.print_examples()
        
        print(f"{c['blue']}Enter your goal:{c['reset']} ", end='')
        
        try:
            goal = input().strip()
        except KeyboardInterrupt:
            print(f"\n{c['yellow']}Cancelled{c['reset']}")
            sys.exit(0)
        
        # Default goal
        if not goal:
            goal = "General supervision and error correction"
            print(f"\n{c['dim']}Using default goal: {goal}{c['reset']}\n")
        
        # Show confirmation
        print(f"\n{c['green']}{'='*60}{c['reset']}")
        print(f"{c['green']}✓ Configuration Complete{c['reset']}")
        print(f"   Mode: {mode_name_map[mode]}")
        print(f"   Goal: {goal}")
        print(f"{c['green']}{'='*60}{c['reset']}")
        print(f"\n{c['cyan']}🚀 Starting monitor...{c['reset']}\n")
        
        return goal, mode
    
    def get_goal(self) -> str:
        """Compatibility method: get goal only."""
        goal, _ = self.get_user_input()
        return goal


# Unified external call interface
def get_user_goal() -> str:
    """Return goal string."""
    modern_input = ModernInput()
    return modern_input.get_goal()


def get_user_context() -> Tuple[str, str]:
    """Return (goal, mode)."""
    modern_input = ModernInput()
    return modern_input.get_user_input()


if __name__ == "__main__":
    # Standalone test
    modern_input = ModernInput()
    goal, mode = modern_input.get_user_input()
    print(f"\nFinal mode: {mode}")
    print(f"Final goal: {goal}\n")
