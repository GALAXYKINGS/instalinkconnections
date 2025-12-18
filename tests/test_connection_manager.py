"""
Tests for connection manager.
"""

import pytest
from instalink.connection_manager import ConnectionManager
from instalink.services import (
    FiberService, CableService, InternetService, TelephonyService,
    ServiceStatus
)


def test_connection_manager_creation():
    """Test connection manager initialization."""
    manager = ConnectionManager("TestLink")
    assert manager.name == "TestLink"
    assert len(manager.services) == 0


def test_add_service():
    """Test adding services to manager."""
    manager = ConnectionManager()
    fiber = FiberService("fiber-1")
    
    assert manager.add_service(fiber) is True
    assert len(manager.services) == 1
    assert "fiber-1" in manager.services


def test_add_duplicate_service():
    """Test adding duplicate service fails."""
    manager = ConnectionManager()
    fiber1 = FiberService("fiber-1")
    fiber2 = FiberService("fiber-1")
    
    assert manager.add_service(fiber1) is True
    assert manager.add_service(fiber2) is False


def test_remove_service():
    """Test removing service from manager."""
    manager = ConnectionManager()
    fiber = FiberService("fiber-1")
    
    manager.add_service(fiber)
    assert manager.remove_service("fiber-1") is True
    assert len(manager.services) == 0


def test_remove_nonexistent_service():
    """Test removing nonexistent service fails."""
    manager = ConnectionManager()
    assert manager.remove_service("nonexistent") is False


def test_connect_service():
    """Test connecting a specific service."""
    manager = ConnectionManager()
    internet = InternetService("internet-1")
    manager.add_service(internet)
    
    assert manager.connect_service("internet-1") is True
    assert internet.status == ServiceStatus.CONNECTED


def test_disconnect_service():
    """Test disconnecting a specific service."""
    manager = ConnectionManager()
    internet = InternetService("internet-1")
    manager.add_service(internet)
    manager.connect_service("internet-1")
    
    assert manager.disconnect_service("internet-1") is True
    assert internet.status == ServiceStatus.DISCONNECTED


def test_connect_all_services():
    """Test connecting all services."""
    manager = ConnectionManager()
    manager.add_service(FiberService("fiber-1"))
    manager.add_service(InternetService("internet-1"))
    manager.add_service(TelephonyService("telephony-1"))
    
    results = manager.connect_all()
    assert len(results) == 3
    assert all(results.values())
    assert len(manager.get_connected_services()) == 3


def test_disconnect_all_services():
    """Test disconnecting all services."""
    manager = ConnectionManager()
    manager.add_service(FiberService("fiber-1"))
    manager.add_service(InternetService("internet-1"))
    
    manager.connect_all()
    results = manager.disconnect_all()
    assert len(results) == 2
    assert all(results.values())
    assert len(manager.get_connected_services()) == 0


def test_get_service_status():
    """Test getting status of a specific service."""
    manager = ConnectionManager()
    fiber = FiberService("fiber-1")
    manager.add_service(fiber)
    
    status = manager.get_service_status("fiber-1")
    assert status is not None
    assert status["service_id"] == "fiber-1"
    assert status["service_type"] == "fiber"


def test_get_nonexistent_service_status():
    """Test getting status of nonexistent service returns None."""
    manager = ConnectionManager()
    assert manager.get_service_status("nonexistent") is None


def test_get_all_status():
    """Test getting status of all services."""
    manager = ConnectionManager("TestLink")
    manager.add_service(FiberService("fiber-1"))
    manager.add_service(InternetService("internet-1"))
    
    status = manager.get_all_status()
    assert status["manager"] == "TestLink"
    assert status["total_services"] == 2
    assert "fiber-1" in status["services"]
    assert "internet-1" in status["services"]


def test_get_connected_services():
    """Test getting list of connected services."""
    manager = ConnectionManager()
    manager.add_service(FiberService("fiber-1"))
    manager.add_service(InternetService("internet-1"))
    manager.add_service(CableService("cable-1"))
    
    manager.connect_service("fiber-1")
    manager.connect_service("cable-1")
    
    connected = manager.get_connected_services()
    assert len(connected) == 2
    assert "fiber-1" in connected
    assert "cable-1" in connected
    assert "internet-1" not in connected


def test_get_services_by_type():
    """Test getting services by type."""
    manager = ConnectionManager()
    manager.add_service(FiberService("fiber-1"))
    manager.add_service(FiberService("fiber-2"))
    manager.add_service(InternetService("internet-1"))
    
    fiber_services = manager.get_services_by_type("fiber")
    assert len(fiber_services) == 2
    assert "fiber-1" in fiber_services
    assert "fiber-2" in fiber_services


def test_diagnose():
    """Test diagnostics on all services."""
    manager = ConnectionManager("TestLink")
    manager.add_service(FiberService("fiber-1"))
    manager.add_service(InternetService("internet-1"))
    
    manager.connect_service("fiber-1")
    
    diagnostics = manager.diagnose()
    assert diagnostics["manager"] == "TestLink"
    assert "services" in diagnostics
    assert diagnostics["services"]["fiber-1"]["healthy"] is True
    assert diagnostics["services"]["internet-1"]["healthy"] is False
    assert "overall_health" in diagnostics


def test_remove_connected_service():
    """Test removing a connected service disconnects it first."""
    manager = ConnectionManager()
    internet = InternetService("internet-1")
    manager.add_service(internet)
    manager.connect_service("internet-1")
    
    assert manager.remove_service("internet-1") is True
    assert internet.status == ServiceStatus.DISCONNECTED
