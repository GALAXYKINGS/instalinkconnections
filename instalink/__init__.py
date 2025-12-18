"""
InstaLink Connections - All-in-one wire management for fiber, cable, internet, and telephony.
"""

from .connection_manager import ConnectionManager
from .services import FiberService, CableService, InternetService, TelephonyService

__version__ = "1.0.0"
__all__ = [
    "ConnectionManager",
    "FiberService",
    "CableService",
    "InternetService",
    "TelephonyService",
]
