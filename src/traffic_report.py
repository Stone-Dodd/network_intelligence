
class TrafficReport:
    def __init__(self, packet_records):
        self.packet_records = packet_records
    def get_total_packets(self):
        return len(self.packet_records)
    def get_protocol_counts(self):
        protocol_statistics = {}
        for packet in self.packet_records:
            protocol = packet.protocol
            if protocol in protocol_statistics:
                protocol_statistics[protocol] += 1
            else:
                protocol_statistics[protocol] = 1
        return protocol_statistics
    def get_source_ip_counts(self):
        src_ip_statistics = {}
        for ip_address in self.packet_records:
            ip = ip_address.src_ip
            if ip in src_ip_statistics:
                src_ip_statistics[ip] += 1
            else:
                src_ip_statistics[ip] = 1
        return src_ip_statistics
    def get_destination_ip_counts(self):
        dst_ip_statistics = {}
        for ip_address in self.packet_records:
            ip = ip_address.dst_ip
            if ip in dst_ip_statistics:
                dst_ip_statistics[ip] += 1
            else:
                dst_ip_statistics[ip] = 1
        return dst_ip_statistics
    def get_destination_port_counts(self):
        destination_port_statistics = {}
        for dst_port in self.packet_records:
            port = dst_port.dst_port
            if port is not None:
                if port in destination_port_statistics:
                    destination_port_statistics[port] += 1
                else:
                    destination_port_statistics[port] = 1
        return destination_port_statistics
    def get_total_traffic_volume(self):
        total_volume = 0
        