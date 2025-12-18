#!/usr/bin/env python3
"""
Basic usage example for InstaLink Connections.
Demonstrates how to set up and manage fiber, cable, internet, and telephony services.
"""

from instalink import ConnectionManager, FiberService, CableService, InternetService, TelephonyService
from instalink.diagnostics import ConnectionDiagnostics


def main():
    print("=" * 60)
    print("InstaLink Connections - All-in-One Wire Management")
    print("=" * 60)
    print()
    
    # Create connection manager
    manager = ConnectionManager("Home-Network")
    print(f"✓ Created connection manager: {manager.name}")
    print()
    
    # Add fiber optic service
    fiber = FiberService("fiber-main", wavelength=1550, power_dbm=-5.0)
    manager.add_service(fiber)
    print(f"✓ Added fiber service: {fiber.service_id}")
    print(f"  - Wavelength: {fiber.config['wavelength_nm']} nm")
    print(f"  - Power: {fiber.config['power_dbm']} dBm")
    print()
    
    # Add cable TV service
    cable = CableService("cable-main", frequency_mhz=750, channels=200)
    manager.add_service(cable)
    print(f"✓ Added cable service: {cable.service_id}")
    print(f"  - Frequency: {cable.config['frequency_mhz']} MHz")
    print(f"  - Channels: {cable.config['channels']}")
    print()
    
    # Add internet service
    internet = InternetService("internet-main", bandwidth_mbps=1000, ip_version="IPv4")
    manager.add_service(internet)
    print(f"✓ Added internet service: {internet.service_id}")
    print(f"  - Bandwidth: {internet.config['bandwidth_mbps']} Mbps")
    print(f"  - IP Version: {internet.config['ip_version']}")
    print()
    
    # Add telephony service
    telephony = TelephonyService("telephony-main", lines=2, codec="G.722")
    manager.add_service(telephony)
    print(f"✓ Added telephony service: {telephony.service_id}")
    print(f"  - Lines: {telephony.config['lines']}")
    print(f"  - Codec: {telephony.config['codec']}")
    print()
    
    # Connect all services
    print("-" * 60)
    print("Connecting all services...")
    print("-" * 60)
    results = manager.connect_all()
    
    for service_id, success in results.items():
        status = "✓ Connected" if success else "✗ Failed"
        print(f"{status}: {service_id}")
    print()
    
    # Show overall status
    print("-" * 60)
    print("Overall Status")
    print("-" * 60)
    all_status = manager.get_all_status()
    print(f"Manager: {all_status['manager']}")
    print(f"Total Services: {all_status['total_services']}")
    print(f"Connected Services: {len(manager.get_connected_services())}")
    print()
    
    # Show service details
    print("-" * 60)
    print("Service Details")
    print("-" * 60)
    
    # Fiber details
    if fiber.status.value == "connected":
        signal = fiber.get_signal_quality()
        print(f"\nFiber Service ({fiber.service_id}):")
        print(f"  Status: {fiber.status.value}")
        print(f"  Signal Quality: {signal['quality']}")
        print(f"  Attenuation: {signal['attenuation']:.2f} dB")
    
    # Cable details
    if cable.status.value == "connected":
        channels = cable.get_channel_info()
        print(f"\nCable Service ({cable.service_id}):")
        print(f"  Status: {cable.status.value}")
        print(f"  Available Channels: {channels['available_channels']}")
        print(f"  Standard: {channels['standard']}")
    
    # Internet details
    if internet.status.value == "connected":
        bandwidth = internet.get_bandwidth_info()
        print(f"\nInternet Service ({internet.service_id}):")
        print(f"  Status: {internet.status.value}")
        print(f"  Bandwidth: {bandwidth['bandwidth']}")
        print(f"  Speed Rating: {bandwidth['speed_rating']}")
    
    # Telephony details
    if telephony.status.value == "connected":
        lines = telephony.get_line_info()
        print(f"\nTelephony Service ({telephony.service_id}):")
        print(f"  Status: {telephony.status.value}")
        print(f"  Available Lines: {lines['available_lines']}")
        print(f"  Quality: {lines['quality']}")
    
    print()
    
    # Run diagnostics
    print("-" * 60)
    print("Running Diagnostics")
    print("-" * 60)
    diagnostics = manager.diagnose()
    print(f"Overall Health: {diagnostics['overall_health']}")
    print()
    
    # Detailed diagnostics
    detailed = ConnectionDiagnostics.run_full_diagnostics(manager.services)
    
    if detailed['fiber_services']:
        print("Fiber Services:")
        for service_id, diag in detailed['fiber_services'].items():
            print(f"  {service_id}: {diag['quality']}")
            for rec in diag.get('recommendations', []):
                print(f"    - {rec}")
    
    if detailed['internet_services']:
        print("\nInternet Services:")
        for service_id, diag in detailed['internet_services'].items():
            print(f"  {service_id}: {diag['speed_rating']}")
            for rec in diag.get('recommendations', []):
                print(f"    - {rec}")
    
    print()
    print("=" * 60)
    print("All services configured and running!")
    print("=" * 60)


if __name__ == "__main__":
    main()
