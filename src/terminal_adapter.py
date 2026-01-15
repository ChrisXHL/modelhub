#!/usr/bin/env python3
"""
Terminal Adapter - Multi-terminal Unified Abstraction Layer
Supports iTerm2, tmux, Windows Terminal
"""
import os
import sys
from abc import ABC, abstractmethod
from typing import Optional, Tuple


class TerminalAdapter(ABC):
    """Terminal adapter abstract base class."""
    
    @abstractmethod
    async def get_screen_content(self) -> str:
        """Get screen content from target terminal."""
        pass
    
    @abstractmethod
    async def send_text(self, text: str):
        """Send text to target terminal."""
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """Check if this terminal type is available."""
        pass
    
    @abstractmethod
    async def setup(self) -> bool:
        """Initialize connection, return success status."""
        pass


class Iterm2Adapter(TerminalAdapter):
    """iTerm2 adapter (macOS)."""
    
    def __init__(self):
        self.connection = None
        self.target_session = None
        self.app = None
    
    def is_available(self) -> bool:
        # Check if running in iTerm2
        return 'ITERM_SESSION_ID' in os.environ
    
    async def setup(self) -> bool:
        try:
            import iterm2
            return True
        except ImportError:
            print("[Error] iterm2 library not installed. Run: pip install iterm2")
            return False
    
    async def setup_with_connection(self, connection):
        """Called inside iterm2.run_forever."""
        import iterm2
        self.connection = connection
        self.app = await iterm2.async_get_app(connection)
        
        current_session = self.app.current_terminal_window.current_tab.current_session
        current_tab = self.app.current_terminal_window.current_tab
        
        if not current_tab:
            return False
        
        sessions = current_tab.sessions
        if len(sessions) < 2:
            print(">>> WARNING: Running in Single Pane Mode.")
            self.target_session = current_session
        else:
            for s in sessions:
                if s.session_id != current_session.session_id:
                    self.target_session = s
                    break
        
        if not self.target_session:
            self.target_session = current_session
        
        return True
    
    async def get_screen_content(self) -> str:
        if not self.target_session:
            return ""
        screen_contents = await self.target_session.async_get_screen_contents()
        lines = []
        for i in range(screen_contents.number_of_lines):
            line = screen_contents.line(i).string
            lines.append(line)
        return "\n".join(lines[-100:])
    
    async def send_text(self, text: str):
        if self.target_session:
            await self.target_session.async_send_text(text)


class TmuxAdapter(TerminalAdapter):
    """tmux adapter (macOS/Linux/WSL)."""
    
    def __init__(self):
        self.server = None
        self.target_pane = None
    
    def is_available(self) -> bool:
        return 'TMUX' in os.environ
    
    async def setup(self) -> bool:
        try:
            import libtmux
            self.server = libtmux.Server()
            
            # Get current session and window
            session = self.server.sessions[0] if self.server.sessions else None
            if not session:
                print("[Error] No tmux session found")
                return False
            
            window = session.attached_window
            panes = window.panes
            
            # Find "another" pane
            current_pane_id = os.environ.get('TMUX_PANE', '')
            
            if len(panes) < 2:
                print(">>> WARNING: Running in Single Pane Mode.")
                self.target_pane = panes[0]
            else:
                for pane in panes:
                    if pane.pane_id != current_pane_id:
                        self.target_pane = pane
                        break
            
            if not self.target_pane:
                self.target_pane = panes[0]
            
            return True
        except ImportError:
            print("[Error] libtmux not installed. Run: pip install libtmux")
            return False
        except Exception as e:
            print(f"[Error] tmux initialization failed: {e}")
            return False
    
    async def get_screen_content(self) -> str:
        if not self.target_pane:
            return ""
        content = self.target_pane.capture_pane()
        if isinstance(content, list):
            return "\n".join(content[-100:])
        return str(content)
    
    async def send_text(self, text: str):
        if self.target_pane:
            self.target_pane.send_keys(text, enter=True)


class WindowsTerminalAdapter(TerminalAdapter):
    """Windows Terminal adapter."""
    
    def __init__(self):
        self.console_handle = None
    
    def is_available(self) -> bool:
        return os.name == 'nt'
    
    async def setup(self) -> bool:
        if os.name != 'nt':
            return False
        
        try:
            import ctypes
            from ctypes import wintypes
            
            STD_OUTPUT_HANDLE = -11
            self.console_handle = ctypes.windll.kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
            
            print("[Info] Windows Terminal adapter initialized.")
            print("[Warning] Windows mode requires manual target window specification.")
            return True
        except Exception as e:
            print(f"[Error] Windows Terminal initialization failed: {e}")
            return False
    
    async def get_screen_content(self) -> str:
        if os.name != 'nt':
            return ""
        return "[Windows] Screen reading not fully implemented. Use tmux in WSL."
    
    async def send_text(self, text: str):
        """Use pyautogui for keyboard simulation."""
        try:
            import pyautogui
            pyautogui.typewrite(text, interval=0.01)
            pyautogui.press('enter')
        except ImportError:
            print("[Error] pyautogui not installed. Run: pip install pyautogui")
        except Exception as e:
            print(f"[Error] Failed to send text: {e}")


def detect_terminal() -> Tuple[str, Optional[TerminalAdapter]]:
    """Auto-detect current terminal type and return corresponding adapter."""
    
    # Priority: iTerm2 > tmux > Windows Terminal
    if 'ITERM_SESSION_ID' in os.environ:
        return 'iterm2', Iterm2Adapter()
    
    if 'TMUX' in os.environ:
        return 'tmux', TmuxAdapter()
    
    if os.name == 'nt':
        return 'windows', WindowsTerminalAdapter()
    
    return 'unknown', None


if __name__ == "__main__":
    terminal_type, adapter = detect_terminal()
    print(f"Detected terminal: {terminal_type}")
    if adapter:
        print(f"Adapter available: {adapter.is_available()}")
    else:
        print("No suitable terminal adapter found.")
        print("Supported terminals: iTerm2, tmux, Windows Terminal")
