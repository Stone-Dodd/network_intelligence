# Network Traffic Intelligence

## Project Overview

Network Traffic Intelligence is a Python-based network packet analysis application developed using Scapy.

The application reads packet capture (PCAP) files, analyzes IP traffic, extracts packet information, and generates statistics about network activity.

The project demonstrates object-oriented programming, packet analysis, data collections, and network traffic reporting.

## Features

- Load network traffic from PCAP files.
- Analyze IPv4 and IPv6 packets.
- Identify TCP and UDP protocols and record other supported IP payload protocols.
- Extract source and destination IP addresses.
- Extract source and destination port numbers when available.
- Record packet sizes.
- Generate protocol distribution statistics.
- Calculate source and destination IP statistics.
- Calculate destination port statistics.
- Calculate total network traffic volume.

## Project Structure

```text
network-intelligence/
├── main.py
├── src/
│   ├── __init__.py
│   ├── packet_analyzer.py
│   ├── packet_info.py
│   └── traffic_report.py
├── captures/
│   └── sample.pcap
├── reports/
├── tests/
│   ├── __init__.py
│   ├── test_packet_analyzer.py
│   └── test_traffic_report.py
├── requirements.txt
└── README.md
```

## Object-Oriented Design

The application uses three primary classes:

### PacketInfo

Represents an individual analyzed packet and stores its metadata:

- Source IP address
- Destination IP address
- Protocol
- Source port
- Destination port
- Packet size

### PacketAnalyzer

Responsible for loading and analyzing packet capture files.

Its responsibilities include:

- Loading PCAP files.
- Identifying IPv4 and IPv6 packets.
- Extracting TCP and UDP information.
- Creating PacketInfo objects.
- Maintaining a collection of analyzed packet records.

### TrafficReport

Responsible for analyzing the collected packet records and generating network statistics.

Its methods calculate:

- Total packets analyzed.
- Protocol distribution.
- Source IP counts.
- Destination IP counts.
- Destination port counts.
- Total traffic volume.

## Requirements

- Python 3
- Scapy 2.8.0

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Stone-Dodd/network_intelligence
   cd network_intelligence
   ```

2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

3. Activate the virtual environment:

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create the captures directory:

   ```bash
   mkdir -p captures
   ```
6. Place a PCAP file at:

   ```text
   captures/sample.pcap
   ```

## Running the Application

From the project root directory, execute:

```bash
python3 main.py
```

The application will load the capture file, analyze the packets, and display network traffic statistics.

## Running Tests

Run the PacketAnalyzer tests:

```bash
python3 -m tests.test_packet_analyzer
```

Run the TrafficReport tests:

```bash
python3 -m tests.test_traffic_report
```

Run all automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## Testing Results

The application has been tested using a 100-packet PCAP capture.

Observed results:

| Metric | Result |
|---|---:|
| Total packets analyzed | 100 |
| UDP packets | 77 |
| TCP packets | 23 |
| Total traffic volume | 9,772 bytes |
| Automated unit tests | 10 passed |

## Notes

PCAP files are excluded from version control. Users must provide their own capture file at `captures/sample.pcap` to run the application.

Only analyze network traffic that you own or have permission to inspect.

## Technologies

- Python
- Scapy
- Object-Oriented Programming
- PCAP packet analysis
- `unittest`
