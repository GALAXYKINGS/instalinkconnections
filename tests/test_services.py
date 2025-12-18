"""
Tests for connection services.
"""

import pytest
from instalink.services import (
    FiberService, CableService, InternetService, TelephonyService,
    ServiceStatus
)


def test_fiber_service_creation():
    """Test fiber service initialization."""
    fiber = FiberService("fiber-1", wavelength=1550, power_dbm=-5.0)
    assert fiber.service_id == "fiber-1"
    assert fiber.service_type == "fiber"
    assert fiber.status == ServiceStatus.DISCONNECTED
    assert fiber.config["wavelength_nm"] == 1550
    assert fiber.config["power_dbm"] == -5.0


def test_fiber_service_connection():
    """Test fiber service connection."""
    fiber = FiberService("fiber-1", power_dbm=-5.0)
    assert fiber.connect() is True
    assert fiber.status == ServiceStatus.CONNECTED
    
    signal = fiber.get_signal_quality()
    assert "wavelength" in signal
    assert "power" in signal
    assert "quality" in signal


def test_fiber_service_low_power_error():
    """Test fiber service with low power fails."""
    fiber = FiberService("fiber-1", power_dbm=-25.0)
    assert fiber.connect() is False
    assert fiber.status == ServiceStatus.ERROR
    assert "too low" in fiber.error_message.lower()


def test_cable_service_creation():
    """Test cable service initialization."""
    cable = CableService("cable-1", frequency_mhz=750, channels=200)
    assert cable.service_id == "cable-1"
    assert cable.service_type == "cable"
    assert cable.status == ServiceStatus.DISCONNECTED
    assert cable.config["frequency_mhz"] == 750
    assert cable.config["channels"] == 200


def test_cable_service_connection():
    """Test cable service connection."""
    cable = CableService("cable-1")
    assert cable.connect() is True
    assert cable.status == ServiceStatus.CONNECTED
    
    channels = cable.get_channel_info()
    assert "available_channels" in channels
    assert "standard" in channels


def test_cable_service_invalid_frequency():
    """Test cable service with invalid frequency fails."""
    cable = CableService("cable-1", frequency_mhz=2000)
    assert cable.connect() is False
    assert cable.status == ServiceStatus.ERROR


def test_internet_service_creation():
    """Test internet service initialization."""
    internet = InternetService("internet-1", bandwidth_mbps=1000)
    assert internet.service_id == "internet-1"
    assert internet.service_type == "internet"
    assert internet.status == ServiceStatus.DISCONNECTED
    assert internet.config["bandwidth_mbps"] == 1000


def test_internet_service_connection():
    """Test internet service connection."""
    internet = InternetService("internet-1", bandwidth_mbps=1000)
    assert internet.connect() is True
    assert internet.status == ServiceStatus.CONNECTED
    
    bandwidth = internet.get_bandwidth_info()
    assert "bandwidth" in bandwidth
    assert "speed_rating" in bandwidth
    assert bandwidth["speed_rating"] == "gigabit"


def test_internet_service_low_bandwidth():
    """Test internet service with insufficient bandwidth fails."""
    internet = InternetService("internet-1", bandwidth_mbps=0)
    assert internet.connect() is False
    assert internet.status == ServiceStatus.ERROR


def test_telephony_service_creation():
    """Test telephony service initialization."""
    telephony = TelephonyService("telephony-1", lines=2, codec="G.722")
    assert telephony.service_id == "telephony-1"
    assert telephony.service_type == "telephony"
    assert telephony.status == ServiceStatus.DISCONNECTED
    assert telephony.config["lines"] == 2
    assert telephony.config["codec"] == "G.722"


def test_telephony_service_connection():
    """Test telephony service connection."""
    telephony = TelephonyService("telephony-1", lines=2)
    assert telephony.connect() is True
    assert telephony.status == ServiceStatus.CONNECTED
    
    lines = telephony.get_line_info()
    assert "available_lines" in lines
    assert "protocol" in lines


def test_service_disconnect():
    """Test service disconnection."""
    internet = InternetService("internet-1")
    internet.connect()
    assert internet.status == ServiceStatus.CONNECTED
    
    assert internet.disconnect() is True
    assert internet.status == ServiceStatus.DISCONNECTED


def test_service_status():
    """Test service status reporting."""
    fiber = FiberService("fiber-1")
    status = fiber.get_status()
    
    assert status["service_id"] == "fiber-1"
    assert status["service_type"] == "fiber"
    assert status["status"] == "disconnected"
    assert status["error"] is None
