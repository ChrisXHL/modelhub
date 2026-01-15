#!/usr/bin/env python3
"""
AgentCompass - Main Entry Point

Multi-terminal AI monitoring assistant that supervises and guides
other AI coding agents (like OpenCode, Cursor, etc.)

Usage:
    python -m agentcompass.main [--terminal iterm2|tmux|windows]
    python -m agentcompass.main --help
"""
import os
import sys
import asyncio
import argparse
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from terminal_adapter import detect_terminal, TmuxAdapter, WindowsTerminalAdapter
from modern_input import get_user_context
from unified_client import UnifiedClient

# Configuration defaults
DEBOUNCE_SECONDS = 2.0
COOLDOWN_SECONDS = 5.0


def clean_reply(text: str) -> str:
    """Remove Markdown, reasoning, and excessive whitespace."""
    import re
    
    # Remove code blocks
    text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    # Remove inline code
    text = re.sub(r'`[^`]+`', '', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    
    # Remove analysis prefixes
    lines = text.split('\n')
    clean_lines = [
        line for line in lines 
        if not line.lower().startswith(('analysis:', 'reasoning:', 'thought:', 'note:'))
    ]
    text = "\n".join(clean_lines)
    
    return text.strip()


async def run_with_adapter(adapter, user_goal: str, user_mode: str, client):
    """Run monitoring loop with specified terminal adapter."""
    
    config = client.config
    debounce_sec = config.get("behavior", {}).get("debounce_seconds", DEBOUNCE_SECONDS)
    cooldown_sec = config.get("behavior", {}).get("cooldown_seconds", COOLDOWN_SECONDS)
    max_history = config.get("behavior", {}).get("max_history_turns", 5)
    
    previous_text = ""
    last_change_time = 0
    is_stable = False
    last_reply_time = 0
    
    HISTORY_BUFFER = []
    
    # Error detection patterns
    error_patterns = config.get("behavior", {}).get("error_patterns", [
        'Traceback', 'Error:', 'Exception:', 'SyntaxError:', 'TypeError:',
        'NameError:', 'ValueError:', 'panic:', 'fatal error:'
    ])
    
    while True:
        try:
            current_text = await adapter.get_screen_content()
            now = 0  # Would use time.time() in real implementation
            
            if current_text != previous_text:
                last_change_time = now
                previous_text = current_text
                is_stable = False
            else:
                time_stable = now - last_change_time
                
                if time_stable > debounce_sec and not is_stable:
                    is_stable = True
                    
                    if now - last_reply_time > cooldown_sec:
                        history_count = len(HISTORY_BUFFER) // 2
                        print(f"[Stable] Reading {len(current_text)} chars. Memory: {history_count} turns.")
                        
                        # Error silence detection (guidance mode)
                        has_error = any(pattern in current_text for pattern in error_patterns)
                        if has_error and user_mode == 'guidance':
                            print("[Skip] Detected error in terminal. Staying silent in guidance mode.")
                            last_reply_time = now
                            continue
                        
                        # Build history context
                        history_context = ""
                        if HISTORY_BUFFER:
                            history_context = "\n--- Recent Conversation Memory ---\n"
                            for msg in HISTORY_BUFFER:
                                role_tag = "🤖 AI" if msg['role'] == 'assistant' else "🖥️ Screen"
                                content_preview = msg['content'].replace('\n', ' ')[:80]
                                history_context += f"{role_tag}: {content_preview}...\n"
                            history_context += "--- End of history ---\n"
                        
                        # Build prompt based on mode
                        if user_mode == 'execution':
                            dynamic_prompt = (
                                f"You are a **Senior Technical Partner**. User's goal: '{user_goal}'.\n"
                                f"{history_context}\n"
                                f"Analyze screen content and provide executable code/commands.\n"
                                f"Rules: Reply 'Y' to confirm prompts; ignore status bar; output plain text; "
                                f"output [GOAL_COMPLETED] when done."
                            )
                        else:
                            dynamic_prompt = (
                                f"You are a **Strict Professional Editor/Technical Director**. "
                                f"User's goal: '{user_goal}'.\n"
                                f"{history_context}\n"
                                f"Analyze screen content and provide guidance.\n"
                                f"Rules: Advice only, no code; Reply 'Y' to confirm prompts; "
                                f"output [GOAL_COMPLETED] when done."
                            )
                        
                        # Get AI response
                        reply = client.complete(
                            messages=[{"role": "user", "content": current_text}],
                            system_prompt=dynamic_prompt
                        )
                        
                        print(f"[Debug] Raw AI Reply: '{reply}'")
                        
                        if "[NO_REPLY]" in reply:
                            pass
                        elif "[GOAL_COMPLETED]" in reply:
                            print("\n🎉 Goal achieved! AI monitor stopping.")
                            break
                        else:
                            cleaned = clean_reply(reply)
                            if cleaned:
                                print(f"\n[AI Reply]: {cleaned}")
                                await adapter.send_text(cleaned)
                                
                                HISTORY_BUFFER.append({"role": "user", "content": current_text[-1000:].strip()})
                                HISTORY_BUFFER.append({"role": "assistant", "content": cleaned})
                                if len(HISTORY_BUFFER) > max_history * 2:
                                    HISTORY_BUFFER = HISTORY_BUFFER[-max_history * 2:]
                            
                            last_reply_time = now
            
        except Exception as e:
            print(f"Error: {e}")
        
        await asyncio.sleep(0.5)


async def main_tmux():
    """tmux mode entry point."""
    user_goal, user_mode = get_user_context()
    
    adapter = TmuxAdapter()
    if not await adapter.setup():
        print("Failed to initialize tmux adapter.")
        return
    
    client = UnifiedClient("config.yaml")
    
    print("AgentCompass Monitor Started (tmux mode).")
    print(f"Mode: {user_mode}")
    print("Press Ctrl+C to stop.")
    
    await run_with_adapter(adapter, user_goal, user_mode, client)


async def main_windows():
    """Windows Terminal mode entry point."""
    user_goal, user_mode = get_user_context()
    
    adapter = WindowsTerminalAdapter()
    if not await adapter.setup():
        print("Failed to initialize Windows Terminal adapter.")
        return
    
    client = UnifiedClient("config.yaml")
    
    print("AgentCompass Monitor Started (Windows mode).")
    print(f"Mode: {user_mode}")
    print("Press Ctrl+C to stop.")
    
    await run_with_adapter(adapter, user_goal, user_mode, client)


def main():
    """Auto-detect terminal and launch."""
    parser = argparse.ArgumentParser(
        description="AgentCompass - AI Agent Supervisor",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m agentcompass.main              # Auto-detect terminal
  python -m agentcompass.main --terminal tmux  # Force tmux mode
  python -m agentcompass.main --help       # Show help
        """
    )
    
    parser.add_argument(
        '--terminal', '-t',
        choices=['iterm2', 'tmux', 'windows', 'auto'],
        default='auto',
        help='Terminal type (default: auto-detect)'
    )
    
    parser.add_argument(
        '--version', '-v',
        action='version',
        version='%(prog)s 1.0.0'
    )
    
    args = parser.parse_args()
    
    # Show banner
    print("🧭 AgentCompass - AI Agent Supervisor")
    print("=" * 50)
    
    if args.terminal == 'auto' or args.terminal == 'iterm2':
        terminal_type, adapter = detect_terminal()
        print(f"Detected terminal: {terminal_type}")
    else:
        terminal_type = args.terminal
        print(f"Using specified terminal: {terminal_type}")
    
    if terminal_type == 'iterm2':
        print("iTerm2 mode requires running passive_ai.py")
        print("See docs for iTerm2 setup: https://docs.agentcompass.ai/iterm2")
    
    elif terminal_type == 'tmux':
        asyncio.run(main_tmux())
    
    elif terminal_type == 'windows':
        asyncio.run(main_windows())
    
    else:
        print("\n❌ No supported terminal detected.")
        print("Supported terminals:")
        print("  - iTerm2 (macOS)")
        print("  - tmux (macOS/Linux/WSL)")
        print("  - Windows Terminal (Windows)")
        print("\nTip: Run this script inside tmux or iTerm2 for best experience.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)
