"""
Service classes for fiber, cable, internet, and telephony connections.
"""

from enum import Enum
from typing import Dict, Optional


class ServiceStatus(Enum):
    """Status of a service connection."""
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    ERROR = "error"


class BaseService:
    """Base class for all connection services."""
    
    def __init__(self, service_id: str, service_type: str):
        self.service_id = service_id
        self.service_type = service_type
        self.status = ServiceStatus.DISCONNECTED
        self.config: Dict = {}
        self.error_message: Optional[str] = None
    
    def connect(self) -> bool:
        """Establish connection for this service."""
        self.status = ServiceStatus.CONNECTING
        try:
            self._establish_connection()
            self.status = ServiceStatus.CONNECTED
            self.error_message = None
            return True
        except Exception as e:
            self.status = ServiceStatus.ERROR
            self.error_message = str(e)
            return False
    
    def disconnect(self) -> bool:
        """Disconnect this service."""
        try:
            self._close_connection()
            self.status = ServiceStatus.DISCONNECTED
            self.error_message = None
            return True
        except Exception as e:
            self.error_message = str(e)
            return False
    
    def get_status(self) -> Dict:
        """Get current status of the service."""
        return {
            "service_id": self.service_id,
            "service_type": self.service_type,
            "status": self.status.value,
            "error": self.error_message,
            "config": self.config
        }
    
    def _establish_connection(self):
        """Internal method to establish connection. Override in subclasses."""
        pass
    
    def _close_connection(self):
        """Internal method to close connection. Override in subclasses."""
        pass


class FiberService(BaseService):
    """Fiber optic connection service."""
    
    def __init__(self, service_id: str, wavelength: int = 1550, power_dbm: float = -3.0):
        super().__init__(service_id, "fiber")
        self.config = {
            "wavelength_nm": wavelength,
            "power_dbm": power_dbm,
            "mode": "single-mode"
        }
    
    def _establish_connection(self):
        """Establish fiber optic connection."""
        # Simulate fiber connection setup
        if self.config["power_dbm"] < -20:
            raise Exception("Signal power too low for fiber connection")
        # Connection successful
    
    def get_signal_quality(self) -> Dict:
        """Get fiber signal quality metrics."""
        if self.status != ServiceStatus.CONNECTED:
            return {"error": "Service not connected"}
        
        return {
            "wavelength": self.config["wavelength_nm"],
            "power": self.config["power_dbm"],
            "attenuation": abs(self.config["power_dbm"]) * 0.2,
            "quality": "excellent" if self.config["power_dbm"] > -10 else "good"
        }


class CableService(BaseService):
    """Cable TV connection service."""
    
    def __init__(self, service_id: str, frequency_mhz: int = 750, channels: int = 200):
        super().__init__(service_id, "cable")
        self.config = {
            "frequency_mhz": frequency_mhz,
            "channels": channels,
            "standard": "DOCSIS 3.1"
        }
    
    def _establish_connection(self):
        """Establish cable TV connection."""
        # Simulate cable connection setup
        if self.config["frequency_mhz"] < 50 or self.config["frequency_mhz"] > 1000:
            raise Exception("Frequency out of range for cable connection")
        # Connection successful
    
    def get_channel_info(self) -> Dict:
        """Get cable channel information."""
        if self.status != ServiceStatus.CONNECTED:
            return {"error": "Service not connected"}
        
        return {
            "available_channels": self.config["channels"],
            "frequency_range": f"50-{self.config['frequency_mhz']} MHz",
            "standard": self.config["standard"]
        }


class InternetService(BaseService):
    """Internet connection service."""
    
    def __init__(self, service_id: str, bandwidth_mbps: int = 1000, ip_version: str = "IPv4"):
        super().__init__(service_id, "internet")
        self.config = {
            "bandwidth_mbps": bandwidth_mbps,
            "ip_version": ip_version,
            "protocol": "TCP/IP"
        }
    
    def _establish_connection(self):
        """Establish internet connection."""
        # Simulate internet connection setup
        if self.config["bandwidth_mbps"] < 1:
            raise Exception("Insufficient bandwidth for internet connection")
        # Connection successful
    
    def get_bandwidth_info(self) -> Dict:
        """Get internet bandwidth information."""
        if self.status != ServiceStatus.CONNECTED:
            return {"error": "Service not connected"}
        
        return {
            "bandwidth": f"{self.config['bandwidth_mbps']} Mbps",
            "ip_version": self.config["ip_version"],
            "protocol": self.config["protocol"],
            "speed_rating": "gigabit" if self.config["bandwidth_mbps"] >= 1000 else "standard"
        }


class TelephonyService(BaseService):
    """Telephony (VoIP) connection service."""
    
    def __init__(self, service_id: str, lines: int = 1, codec: str = "G.711"):
        super().__init__(service_id, "telephony")
        self.config = {
            "lines": lines,
            "codec": codec,
            "protocol": "SIP"
        }
    
    def _establish_connection(self):
        """Establish telephony connection."""
        # Simulate telephony connection setup
        if self.config["lines"] < 1:
            raise Exception("At least one line required for telephony")
        # Connection successful
    
    def get_line_info(self) -> Dict:
        """Get telephony line information."""
        if self.status != ServiceStatus.CONNECTED:
            return {"error": "Service not connected"}
        
        return {
            "available_lines": self.config["lines"],
            "codec": self.config["codec"],
            "protocol": self.config["protocol"],
            "quality": "HD voice" if self.config["codec"] == "G.722" else "standard voice"
        }
