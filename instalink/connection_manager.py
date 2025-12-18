"""
Connection Manager for unified service management.
"""

from typing import Dict, List, Optional
from .services import BaseService, ServiceStatus


class ConnectionManager:
    """Manages all connection services in a unified interface."""
    
    def __init__(self, name: str = "InstaLink"):
        self.name = name
        self.services: Dict[str, BaseService] = {}
    
    def add_service(self, service: BaseService) -> bool:
        """Add a service to the connection manager."""
        if service.service_id in self.services:
            return False
        self.services[service.service_id] = service
        return True
    
    def remove_service(self, service_id: str) -> bool:
        """Remove a service from the connection manager."""
        if service_id not in self.services:
            return False
        
        # Disconnect before removing
        service = self.services[service_id]
        if service.status == ServiceStatus.CONNECTED:
            service.disconnect()
        
        del self.services[service_id]
        return True
    
    def connect_service(self, service_id: str) -> bool:
        """Connect a specific service."""
        if service_id not in self.services:
            return False
        return self.services[service_id].connect()
    
    def disconnect_service(self, service_id: str) -> bool:
        """Disconnect a specific service."""
        if service_id not in self.services:
            return False
        return self.services[service_id].disconnect()
    
    def connect_all(self) -> Dict[str, bool]:
        """Connect all services."""
        results = {}
        for service_id, service in self.services.items():
            results[service_id] = service.connect()
        return results
    
    def disconnect_all(self) -> Dict[str, bool]:
        """Disconnect all services."""
        results = {}
        for service_id, service in self.services.items():
            results[service_id] = service.disconnect()
        return results
    
    def get_service_status(self, service_id: str) -> Optional[Dict]:
        """Get status of a specific service."""
        if service_id not in self.services:
            return None
        return self.services[service_id].get_status()
    
    def get_all_status(self) -> Dict:
        """Get status of all services."""
        return {
            "manager": self.name,
            "total_services": len(self.services),
            "services": {
                service_id: service.get_status()
                for service_id, service in self.services.items()
            }
        }
    
    def get_connected_services(self) -> List[str]:
        """Get list of connected service IDs."""
        return [
            service_id
            for service_id, service in self.services.items()
            if service.status == ServiceStatus.CONNECTED
        ]
    
    def get_services_by_type(self, service_type: str) -> List[str]:
        """Get list of service IDs by type."""
        return [
            service_id
            for service_id, service in self.services.items()
            if service.service_type == service_type
        ]
    
    def diagnose(self) -> Dict:
        """Run diagnostics on all services."""
        from datetime import datetime
        diagnostics = {
            "manager": self.name,
            "timestamp": datetime.now().isoformat(),
            "services": {}
        }
        
        for service_id, service in self.services.items():
            status = service.get_status()
            diagnostics["services"][service_id] = {
                "type": status["service_type"],
                "status": status["status"],
                "healthy": status["status"] == "connected" and status["error"] is None,
                "error": status["error"]
            }
        
        # Calculate overall health
        total = len(self.services)
        healthy = sum(1 for s in diagnostics["services"].values() if s["healthy"])
        diagnostics["overall_health"] = f"{healthy}/{total} services healthy"
        
        return diagnostics
