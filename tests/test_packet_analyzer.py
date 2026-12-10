from src.packet_analyzer import PacketAnalyzer
from src.traffic_report import TrafficReport
from scapy.all import IP, IPv6, ARP

def test_analyze_capture():
    analyzer = PacketAnalyzer("captures/sample.pcap")

    analyzer.load_capture()
    analyzer.analyze_capture()
    
    print("\n=== First Five Analyzed Packets ===")

    for packet in analyzer.packet_records[:5]:
        print(packet)

    report = TrafficReport(analyzer.packet_records)

    print("\n=== Destination Port Counts ===")
    print(report.get_destination_port_counts())

    print("\n=== Total Traffic Volume ===")
    print(report.get_total_traffic_volume(), "bytes")

if __name__ == "__main__":
    test_analyze_capture()