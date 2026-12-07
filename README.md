
# Secure Sensor Messaging System

## 1. Project Overview

This project implements a secure sensor messaging system
using Python socket programming and a publish-subscribe
architecture.

The system compares three communication approaches:

- TCP baseline
- Secure UDP with best-effort delivery
- Secure UDP with reliable delivery

The objective is to investigate the trade-offs between
message delivery reliability, latency, security, and
communication overhead under simulated packet loss.

## 2. Features

- TCP and UDP socket communication
- Publish-subscribe messaging architecture
- Simulated temperature sensor data
- Topic-based message forwarding
- AES-256-GCM authenticated encryption for UDP
- Encrypted acknowledgments
- Configurable packet loss simulation
- Timeout and retransmission mechanisms
- Duplicate and out-of-order message detection
- Configurable message count and transmission interval
- Performance measurement and CSV logging
- Automated statistical analysis and visualization

## 3. System Architecture

The system consists of three main components:

    +-----------+       +--------+       +------------+
    | Publisher | ----> | Server | ----> | Subscriber |
    +-----------+       +--------+       +------------+
          ^                  |
          |                  |
          +------- ACK ------+

### Publisher

Generates simulated temperature measurements and sends
messages containing a sensor ID, topic, sequence number,
temperature value, and timestamp.

### Server

Receives messages from publishers and forwards them to
subscribers registered for the corresponding topic.

The UDP server also supports configurable packet loss
simulation and authenticated encryption.

### Subscriber

Receives sensor messages, verifies encrypted UDP messages,
calculates delivery latency, detects sequence gaps, and
records performance measurements in CSV files.

## 4. Repository Structure

    secure-sensor-messaging/
    ├── server.py
    ├── publisher.py
    ├── subscriber.py
    ├── udp_server.py
    ├── udp_publisher.py
    ├── udp_subscriber.py
    ├── security.py
    ├── metrics.py
    ├── test_security.py
    ├── test_metrics.py
    ├── analyze_results.py
    ├── requirements.txt
    ├── README.md
    ├── AI_USE.md
    ├── .gitignore
    ├── results/
    ├── logs/
    └── figures/

## 5. Installation

The project was developed and tested using Python 3.9
on macOS.

Clone the repository:

```bash
git clone https://github.com/floygamadon/secure-sensor-messaging.git
cd secure-sensor-messaging
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

For Windows:

```powershell
venv\Scripts\activate
```

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Verify the dependencies:

```bash
python3 -m pip check
```

## 6. Encryption Key Setup

Generate a 32-byte AES-256 encryption key:

```bash
python3 -c "from pathlib import Path; import os; p = Path('secret.key'); f = p.open('xb'); f.write(os.urandom(32)); f.close()"
```

On macOS or Linux, restrict access to the key:

```bash
chmod 600 secret.key
```

The publisher, server, and subscriber must use the same
shared encryption key.

The secret.key file is excluded from Git for security
purposes. Never upload or publicly share this file.

The key generation command refuses to overwrite an
existing key.

## 7. Running the TCP Baseline

The TCP server uses localhost port 5001.

Open three separate terminals and activate the virtual
environment in each terminal.

### Terminal 1: Server

```bash
python3 server.py
```

### Terminal 2: Subscriber

```bash
python3 subscriber.py --output tcp_loss0.csv
```

### Terminal 3: Publisher

```bash
python3 -u publisher.py --count 100 --interval 0.5 | tee logs/tcp_loss0_publisher.txt
```

Wait for the publisher to finish, then stop the subscriber
and server using Ctrl+C.

## 8. Running Secure UDP

The secure UDP server uses localhost port 5002.

### Terminal 1: Server

```bash
python3 udp_server.py --loss 0.3
```

Supported experimental loss settings:

- 0.0: No simulated packet loss
- 0.1: 10% simulated packet loss
- 0.3: 30% simulated packet loss

### Terminal 2: Subscriber

```bash
python3 udp_subscriber.py --output udp_reliable_loss30.csv
```

Wait until the subscription acknowledgment is verified.

### Terminal 3: Publisher

Reliable delivery:

```bash
python3 -u udp_publisher.py --mode reliable --count 100 --interval 0.5 | tee logs/udp_reliable_loss30_publisher.txt
```

For best-effort delivery, use:

```bash
python3 -u udp_publisher.py --mode best_effort --count 100 --interval 0.5 | tee logs/udp_best_effort_loss30_publisher.txt
```

For the best-effort experiment, start a new subscriber
with the corresponding output filename:

```bash
python3 udp_subscriber.py --output udp_best_effort_loss30.csv
```

Restart the server and subscriber between experiments.
Use matching CSV and publisher log filenames for each
experimental condition.

Back up existing results before repeating experiments.

## 9. Security Design

The secure UDP implementation uses AES-256-GCM.

Security mechanisms include:

- 256-bit symmetric encryption key
- Random 96-bit nonce for encryption operations
- Authenticated encryption
- Message integrity verification
- Rejection of tampered encrypted messages
- Encrypted acknowledgments
- Base64 encoding for encrypted message representation

Messages are serialized into JSON before encryption.
The nonce and authenticated ciphertext are combined
and encoded using Base64 for transmission.

Base64 is an encoding mechanism, not an encryption
algorithm.

The server decrypts and verifies incoming messages
before forwarding them to subscribers.

## 10. Reliable UDP Design

Best-effort UDP sends messages without retransmitting
lost messages.

Reliable UDP implements application-layer reliability
using:

- Sequence numbers
- Verified acknowledgments
- One-second acknowledgment timeout
- Retransmissions
- Maximum retry limit

When an acknowledgment is not received within the
timeout period, the publisher retransmits the message.

This improves delivery reliability but increases latency
and communication overhead.

Acknowledgments confirm reception by the server.
Subscriber delivery is measured separately.

## 11. Performance Evaluation

Seven experiments were conducted using 100 original
messages per experiment and a configured transmission
interval of 0.5 seconds.

All experiments were conducted on localhost.

The following metrics were measured:

- Packet delivery ratio
- Average latency
- Minimum and maximum latency
- Median latency
- 95th percentile latency
- Latency standard deviation
- Retransmissions
- Experiment duration
- Application throughput
- Duplicate messages

## 12. Experimental Results

| Protocol | Loss | Sent | Received | PDR | Avg. Latency (ms) | Retries |
|---|---:|---:|---:|---:|---:|---:|
| TCP | 0% | 100 | 100 | 100% | 1.833 | N/A |
| UDP Best-Effort | 0% | 100 | 100 | 100% | 7.605 | 0 |
| UDP Best-Effort | 10% | 100 | 89 | 89% | 7.528 | 0 |
| UDP Best-Effort | 30% | 100 | 71 | 71% | 7.791 | 0 |
| UDP Reliable | 0% | 100 | 100 | 100% | 7.644 | 0 |
| UDP Reliable | 10% | 100 | 100 | 100% | 98.307 | 9 |
| UDP Reliable | 30% | 100 | 100 | 100% | 540.008 | 53 |

TCP transport-layer retransmissions were not measured.

## 13. Performance Visualizations

### Packet Delivery Ratio

![Packet Delivery Ratio](figures/packet_delivery_ratio.png)

### Average Latency

![Average Latency](figures/average_latency.png)

### Retransmissions

![Retransmissions](figures/retransmissions.png)

### Experiment Duration

![Experiment Duration](figures/experiment_duration.png)

### Application Throughput

![Throughput](figures/throughput.png)

### Baseline Latency Comparison

![Baseline Latency](figures/baseline_latency.png)

## 14. Results Analysis

Reliable UDP achieved 100% packet delivery in all
three measured packet loss conditions.

At 30% simulated packet loss, best-effort UDP delivered
71 out of 100 messages, while reliable UDP delivered
all 100 messages.

However, reliable UDP required 53 retransmissions and
experienced an average latency of 540.008 ms.

Best-effort UDP maintained relatively low latency for
successfully delivered messages but did not recover
lost messages.

These results demonstrate the trade-off between
reliability, latency, and communication overhead.

## 15. Automated Data Analysis

Run:

```bash
python3 analyze_results.py
```

The script reads the seven experimental CSV files and
publisher logs, calculates performance statistics,
and generates six performance graphs.

The summary is saved to:

    results/experiment_summary.csv

The graphs are saved in:

    figures/

## 16. Testing

Run the security test:

```bash
python3 test_security.py
```

Run the performance metrics test:

```bash
python3 test_metrics.py
```

The security test checks encryption, decryption,
and rejection of tampered messages.

The metrics test checks latency calculations and
CSV logging.

## 17. Limitations

- Experiments were conducted on localhost rather than
  a distributed physical network.
- Packet loss was simulated by the application.
- Each experimental condition was tested once using
  100 original messages.
- TCP and UDP have different application implementations
  and security processing.
- TCP transport-layer retransmissions were not measured.
- Server acknowledgments do not independently guarantee
  delivery to subscribers.
- Shared-key management is simplified.
- The system is an educational prototype, not a
  production-ready secure messaging platform.

## 18. Future Improvements

- Distributed network testing
- Multiple publishers and subscribers
- Repeated experiments and confidence intervals
- Adaptive retransmission timeout
- Congestion control
- Secure key exchange and key rotation
- Replay attack protection
- Subscriber-level delivery acknowledgments
- Comparison with TLS-secured TCP

## 19. Conclusion

This project demonstrates how application-layer security
and reliability mechanisms can be implemented using
Python socket programming.

The experimental results show that reliable UDP can
improve message delivery under simulated packet loss,
but introduces additional latency and retransmission
overhead.

The appropriate communication approach depends on
the reliability, latency, and security requirements
of the sensor application.

## 20. AI Assistance

The use of AI assistance during project development
is documented in AI_USE.md.

---

## Automated Setup, Testing, and Experiment Reproduction

### Tested Environment

- Operating system: macOS 27.0.1
- Architecture: ARM64 (Apple Silicon)
- Python: 3.9.6
- Cryptography: 51.0.1
- Pandas: 2.3.3
- NumPy: 2.0.2
- Matplotlib: 3.9.4

All Python dependency versions are specified in `requirements.txt`.

### Quick Start

Clone the repository:

```bash
git clone https://github.com/floygamadon/secure-sensor-messaging.git
cd secure-sensor-messaging
```

Install dependencies and initialize the project:

```bash
bash scripts/setup.sh
```

The setup script creates a Python virtual environment,
installs dependencies, checks dependency compatibility,
and generates a local 32-byte encryption key if needed.

An existing valid encryption key is preserved.

No administrator privileges or external encryption
services are required.

### Automated Tests

```bash
bash scripts/run_tests.sh
```

The tests verify:

- Successful encryption and decryption.
- Rejection of tampered encrypted messages.
- Correct performance metrics calculations.
- Correct CSV output.

### Quick Experiment Reproduction

```bash
bash scripts/run_experiments.sh --quick
```

Quick mode executes all seven experimental scenarios
using 10 messages per scenario and a 0.1-second
message interval.

The experiment runner automatically starts the server,
subscriber, and publisher, collects results, stops
background processes, and generates analysis graphs.

Ensure that TCP port 5001 and UDP port 5002 are
available before starting the experiments.

### Reproduction Output

New experimental results are stored under:

```text
backups/reproductions/
```

Each reproduction run has its own timestamped directory
containing:

- results/ - Raw CSV files and experiment summary.
- logs/ - Server, publisher, and subscriber logs.
- figures/ - Generated performance graphs.

The original submitted experimental results are preserved.

### Sample Configuration

The file `config/sample_config.json` documents the
network settings, experimental parameters, and encryption
configuration used by the project.

It is a reference configuration, not a configuration
file automatically loaded by the networking programs.

### Reproducibility Verification

A fresh clone of the GitHub repository was tested
successfully on December 6, 2026.

The setup script installed the required dependencies
and generated a new encryption key. All security and
metrics tests passed, and all seven quick experiments
completed successfully.

The original 700-message experiments remain the primary
results used in the project report.

Because packet loss is simulated randomly, reproduced
delivery ratios, retransmission counts, and latency
measurements may differ from the original results.

### Security and Privacy

The UDP implementation uses AES-256-GCM authenticated
encryption. The TCP implementation serves as an
unencrypted baseline.

The encryption key is generated locally and is not
included in the GitHub repository.

Virtual environments, private keys, temporary files,
and reproduction backups are excluded from version control.

This project is an educational localhost prototype,
not a production-ready secure messaging service.

