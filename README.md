# InstaLink Connections

**Fiber, Cable, Internet, and Telephony all-in-one wire management system**

InstaLink Connections is a comprehensive Python library for managing multiple communication services through a unified interface. It provides seamless integration and monitoring for:

- 🌐 **Fiber Optic** connections with signal quality monitoring
- 📺 **Cable TV** services with channel management
- 🌍 **Internet** connectivity with bandwidth tracking
- ☎️ **Telephony** (VoIP) services with multi-line support

## Features

- **Unified Management**: Control all services through a single `ConnectionManager`
- **Status Monitoring**: Real-time status tracking for all connections
- **Diagnostics**: Built-in diagnostics and health checks
- **Service Quality**: Monitor signal quality, bandwidth, and connection health
- **Error Handling**: Robust error detection and reporting
- **Extensible**: Easy to add new service types

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from instalink import ConnectionManager, FiberService, CableService, InternetService, TelephonyService

# Create connection manager
manager = ConnectionManager("My-Network")

# Add services
manager.add_service(FiberService("fiber-1", wavelength=1550, power_dbm=-5.0))
manager.add_service(CableService("cable-1", frequency_mhz=750, channels=200))
manager.add_service(InternetService("internet-1", bandwidth_mbps=1000))
manager.add_service(TelephonyService("telephony-1", lines=2, codec="G.722"))

# Connect all services
results = manager.connect_all()

# Check status
status = manager.get_all_status()
print(f"Connected services: {len(manager.get_connected_services())}")

# Run diagnostics
diagnostics = manager.diagnose()
print(f"Health: {diagnostics['overall_health']}")
```

## Service Types

### Fiber Optic Service

Manages fiber optic connections with wavelength and power monitoring:

```python
fiber = FiberService("fiber-1", wavelength=1550, power_dbm=-5.0)
fiber.connect()
signal_quality = fiber.get_signal_quality()
```

### Cable TV Service

Manages cable TV connections with channel and frequency control:

```python
cable = CableService("cable-1", frequency_mhz=750, channels=200)
cable.connect()
channels = cable.get_channel_info()
```

### Internet Service

Manages internet connectivity with bandwidth tracking:

```python
internet = InternetService("internet-1", bandwidth_mbps=1000, ip_version="IPv4")
internet.connect()
bandwidth = internet.get_bandwidth_info()
```

### Telephony Service

Manages VoIP telephony with multi-line support:

```python
telephony = TelephonyService("telephony-1", lines=2, codec="G.722")
telephony.connect()
line_info = telephony.get_line_info()
```

## Advanced Usage

### Connection Diagnostics

```python
from instalink.diagnostics import ConnectionDiagnostics

# Run full diagnostics on all services
detailed = ConnectionDiagnostics.run_full_diagnostics(manager.services)

# Check specific service quality
fiber_quality = ConnectionDiagnostics.check_fiber_quality(fiber)
internet_speed = ConnectionDiagnostics.check_internet_speed(internet)
```

### Service Management

```python
# Connect specific service
manager.connect_service("fiber-1")

# Disconnect specific service
manager.disconnect_service("internet-1")

# Get services by type
fiber_services = manager.get_services_by_type("fiber")

# Remove service
manager.remove_service("cable-1")
```

## Running the Example

```bash
python examples/basic_usage.py
```

## Running Tests

```bash
pytest tests/
```

## Project Structure

```
instalinkconnections/
├── instalink/
│   ├── __init__.py
│   ├── connection_manager.py   # Unified service management
│   ├── services.py              # Service implementations
│   └── diagnostics.py           # Diagnostic utilities
├── tests/
│   ├── test_services.py
│   └── test_connection_manager.py
├── examples/
│   └── basic_usage.py
├── README.md
├── requirements.txt
└── setup.py
```

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
