import unittest

from src.packet_info import PacketInfo
from src.traffic_report import TrafficReport


def create_test_packets():
    return [
        PacketInfo("192.0.2.1", "198.51.100.1", "TCP", 50000, 443, 100),
        PacketInfo("192.0.2.1", "198.51.100.2", "UDP", 50001, 53, 80),
        PacketInfo("192.0.2.2", "198.51.100.1", "TCP", 50002, 443, 120),
        PacketInfo("192.0.2.3", "198.51.100.3", "UDP", 50003, 53, 60),
        PacketInfo("192.0.2.1", "198.51.100.1", "ICMP", None, None, 40)
    ]


class TestTrafficReport(unittest.TestCase):

    def setUp(self):
        self.report = TrafficReport(create_test_packets())

    def test_total_packets(self):
        self.assertEqual(self.report.get_total_packets(), 5)

    def test_protocol_counts(self):
        self.assertEqual(
            self.report.get_protocol_counts(),
            {"TCP": 2, "UDP": 2, "ICMP": 1}
        )

    def test_source_ip_counts(self):
        self.assertEqual(
            self.report.get_source_ip_counts(),
            {
                "192.0.2.1": 3,
                "192.0.2.2": 1,
                "192.0.2.3": 1
            }
        )

    def test_destination_ip_counts(self):
        self.assertEqual(
            self.report.get_destination_ip_counts(),
            {
                "198.51.100.1": 3,
                "198.51.100.2": 1,
                "198.51.100.3": 1
            }
        )

    def test_destination_port_counts(self):
        self.assertEqual(
            self.report.get_destination_port_counts(),
            {443: 2, 53: 2}
        )

    def test_total_traffic_volume(self):
        self.assertEqual(self.report.get_total_traffic_volume(), 400)


if __name__ == "__main__":
    unittest.main()
