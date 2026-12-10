from src.traffic_report import TrafficReport
from src.packet_analyzer import PacketAnalyzer


def packet_summary():
    analyzer = PacketAnalyzer("captures/sample.pcap")
    analyzer.load_capture()
    analyzer.analyze_capture()

    report = TrafficReport(analyzer.packet_records)

    print("\n=== Network Traffic Intelligence ===")
    print(f"Total Packets Analyzed: {report.get_total_packets()}")

    print("\n=== Protocol Distribution ===")
    for protocol, count in report.get_protocol_counts().items():
        print(f"{protocol}: {count} packets")

    print("\n=== Source IP Statistics ===")
    for ip, count in report.get_source_ip_counts().items():
        print(f"{ip} - {count} packets")

    print("\n=== Destination IP Statistics ===")
    for ip, count in report.get_destination_ip_counts().items():
        print(f"{ip} - {count} packets")

    print("\n=== Destination Port Statistics ===")
    for port, count in report.get_destination_port_counts().items():
        print(f"Destination Port {port}: {count} packets")

    print("\n=== Traffic Volume ===")
    print(f"Total Network Traffic: {report.get_total_traffic_volume()} bytes")


if __name__ == "__main__":
    packet_summary()
