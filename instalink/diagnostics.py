"""
Diagnostics and monitoring utilities for connection services.
"""

from typing import Dict, List
from .services import BaseService, ServiceStatus, FiberService, CableService, InternetService, TelephonyService


class ConnectionDiagnostics:
    """Provides detailed diagnostics for connection services."""
    
    @staticmethod
    def check_fiber_quality(service: FiberService) -> Dict:
        """Check fiber connection quality."""
        if not isinstance(service, FiberService):
            return {"error": "Not a fiber service"}
        
        if service.status != ServiceStatus.CONNECTED:
            return {"status": "disconnected", "quality": "N/A"}
        
        signal_info = service.get_signal_quality()
        power = service.config.get("power_dbm", 0)
        
        # Determine quality level
        if power > -5:
            quality_level = "excellent"
        elif power > -10:
            quality_level = "good"
        elif power > -15:
            quality_level = "fair"
        else:
            quality_level = "poor"
        
        return {
            "status": "connected",
            "quality": quality_level,
            "signal_info": signal_info,
            "recommendations": ConnectionDiagnostics._get_fiber_recommendations(power)
        }
    
    @staticmethod
    def _get_fiber_recommendations(power_dbm: float) -> List[str]:
        """Get recommendations for fiber connection improvement."""
        recommendations = []
        if power_dbm < -15:
            recommendations.append("Check for fiber cable damage or excessive bending")
            recommendations.append("Clean fiber connectors")
        if power_dbm < -10:
            recommendations.append("Verify connector alignment")
        return recommendations if recommendations else ["Connection is optimal"]
    
    @staticmethod
    def check_cable_quality(service: CableService) -> Dict:
        """Check cable TV connection quality."""
        if not isinstance(service, CableService):
            return {"error": "Not a cable service"}
        
        if service.status != ServiceStatus.CONNECTED:
            return {"status": "disconnected", "quality": "N/A"}
        
        channel_info = service.get_channel_info()
        
        return {
            "status": "connected",
            "quality": "good",
            "channel_info": channel_info,
            "recommendations": ["Connection is optimal"]
        }
    
    @staticmethod
    def check_internet_speed(service: InternetService) -> Dict:
        """Check internet connection speed."""
        if not isinstance(service, InternetService):
            return {"error": "Not an internet service"}
        
        if service.status != ServiceStatus.CONNECTED:
            return {"status": "disconnected", "speed": "N/A"}
        
        bandwidth_info = service.get_bandwidth_info()
        bandwidth_mbps = service.config.get("bandwidth_mbps", 0)
        
        # Determine speed rating
        if bandwidth_mbps >= 1000:
            speed_rating = "ultra-fast"
        elif bandwidth_mbps >= 100:
            speed_rating = "fast"
        elif bandwidth_mbps >= 25:
            speed_rating = "moderate"
        else:
            speed_rating = "slow"
        
        return {
            "status": "connected",
            "speed_rating": speed_rating,
            "bandwidth_info": bandwidth_info,
            "recommendations": ConnectionDiagnostics._get_internet_recommendations(bandwidth_mbps)
        }
    
    @staticmethod
    def _get_internet_recommendations(bandwidth_mbps: int) -> List[str]:
        """Get recommendations for internet connection improvement."""
        recommendations = []
        if bandwidth_mbps < 25:
            recommendations.append("Consider upgrading to a faster plan for better performance")
        if bandwidth_mbps < 100:
            recommendations.append("Upgrade recommended for HD streaming and gaming")
        return recommendations if recommendations else ["Connection speed is optimal"]
    
    @staticmethod
    def check_telephony_quality(service: TelephonyService) -> Dict:
        """Check telephony connection quality."""
        if not isinstance(service, TelephonyService):
            return {"error": "Not a telephony service"}
        
        if service.status != ServiceStatus.CONNECTED:
            return {"status": "disconnected", "quality": "N/A"}
        
        line_info = service.get_line_info()
        codec = service.config.get("codec", "G.711")
        
        quality = "HD" if codec == "G.722" else "standard"
        
        return {
            "status": "connected",
            "quality": quality,
            "line_info": line_info,
            "recommendations": ["Voice quality is optimal"]
        }
    
    @staticmethod
    def run_full_diagnostics(services: Dict[str, BaseService]) -> Dict:
        """Run comprehensive diagnostics on all services."""
        results = {
            "fiber_services": {},
            "cable_services": {},
            "internet_services": {},
            "telephony_services": {}
        }
        
        for service_id, service in services.items():
            if isinstance(service, FiberService):
                results["fiber_services"][service_id] = ConnectionDiagnostics.check_fiber_quality(service)
            elif isinstance(service, CableService):
                results["cable_services"][service_id] = ConnectionDiagnostics.check_cable_quality(service)
            elif isinstance(service, InternetService):
                results["internet_services"][service_id] = ConnectionDiagnostics.check_internet_speed(service)
            elif isinstance(service, TelephonyService):
                results["telephony_services"][service_id] = ConnectionDiagnostics.check_telephony_quality(service)
        
        return results
