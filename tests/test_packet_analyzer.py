
import unittest

from scapy.all import IP, IPv6, ARP, UDP, TCP
from src.packet_analyzer import PacketAnalyzer
from src.traffic_report import TrafficReport


class TestPacketAnalyzer(unittest.TestCase):

    def setUp(self):
        self.analyzer = PacketAnalyzer("captures/sample.pcap")

    def test_analyze_ipv4_tcp(self):
        packet = IP(src="192.0.2.1", dst="198.51.100.2") / TCP(
            sport=12345,
            dport=443
        )

        result = self.analyzer.analyze_packet(packet)

        self.assertEqual(result.src_ip, "192.0.2.1")
        self.assertEqual(result.dst_ip, "198.51.100.2")
        self.assertEqual(result.protocol, "TCP")
        self.assertEqual(result.src_port, 12345)
        self.assertEqual(result.dst_port, 443)
        self.assertEqual(result.packet_size, len(packet))

    def test_analyze_ipv6_udp(self):
        packet = IPv6(src="2001:db8::1", dst="2001:db8::2") / UDP(
            sport=54321,
            dport=53
        )

        result = self.analyzer.analyze_packet(packet)

        self.assertEqual(result.src_ip, "2001:db8::1")
        self.assertEqual(result.dst_ip, "2001:db8::2")
        self.assertEqual(result.protocol, "UDP")
        self.assertEqual(result.src_port, 54321)
        self.assertEqual(result.dst_port, 53)
        self.assertEqual(result.packet_size, len(packet))

    def test_analyze_non_ip(self):
        packet = ARP()

        result = self.analyzer.analyze_packet(packet)

        self.assertIsNone(result)

    def test_analyze_capture_no_duplicates(self):
        self.analyzer.raw_packets = [
            IP(src="192.0.2.1", dst="198.51.100.2") / TCP(dport=443)
        ]

        self.analyzer.analyze_capture()
        first_count = len(self.analyzer.packet_records)

        self.analyzer.analyze_capture()
        second_count = len(self.analyzer.packet_records)

        self.assertEqual(first_count, 1)
        self.assertEqual(second_count, 1)


def test_analyze_capture():
    """Manual integration check using the actual sample PCAP."""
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
    unittest.main()
