"""Thin aggregator for backend terminal components.

The original backend.py has been split into smaller modules for clarity while
keeping the underlying code unchanged.
"""

from backend_handler import TerminalHandler
from backend_ws import terminal_websocket_endpoint

__all__ = [
    "TerminalHandler",
    "terminal_websocket_endpoint",
]
