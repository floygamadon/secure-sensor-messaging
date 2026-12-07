# Result Screenshots

## 1. Normal Operation

### Figure 1A - Secure UDP Server and Publisher

![Normal Server and Publisher](01a_normal_server_publisher.png)

The secure UDP server and publisher operate under 0%
simulated packet loss. The publisher sends 10 encrypted
sensor messages and receives 10 verified acknowledgments
with zero retransmissions and zero failed messages.

### Figure 1B - Secure UDP Subscriber

![Normal Subscriber](01b_normal_subscriber.png)

The subscriber successfully receives all 10 sensor
messages. Message authentication is verified using
AES-256-GCM. No duplicate or out-of-order messages
are recorded.

## 2. Simulated Packet Loss and Recovery

### Figure 2A - Simulated Packet Loss

![Packet Loss Server](02a_packet_loss_server.png)

The secure UDP server operates with a simulated packet
loss probability of 30%. Selected incoming sensor
messages are intentionally dropped to demonstrate
unreliable network conditions.

### Figure 2B - Reliable UDP Recovery

![Packet Loss Recovery](02b_packet_loss_recovery.png)

The reliable UDP publisher uses acknowledgments,
timeouts, and retransmissions to recover from
simulated packet loss. Messages that do not receive
an acknowledgment within the timeout period are
retransmitted.

### Figure 2C - Packet Recovery Performance Summary

![Packet Recovery Summary](02c_packet_recovery_summary.png)

The publisher performance summary confirms that all
10 original messages were acknowledged successfully
under 30% simulated packet loss.

A total of 5 retransmissions and 15 transmissions
were recorded, with zero failed messages and a
100% acknowledgment success ratio.

## 3. Security Verification

### Figure 3 - Encryption and Tamper Detection

![Security Test](03_security_test.png)

The security test demonstrates successful AES-256-GCM
encryption and decryption of a sensor message.
The recovered message matches the original message.
An intentionally modified ciphertext is rejected,
demonstrating message integrity verification.

## 4. Main Experimental Results

### Figure 4 - Packet Delivery Ratio

![Main Results](04_main_results.png)

The formal experiment compares UDP best-effort and
reliable UDP at simulated packet loss probabilities
of 0%, 10%, and 30%.

UDP best-effort achieves packet delivery ratios of
100%, 89%, and 71%, respectively. Reliable UDP achieves
100% delivery in all three observed experimental
scenarios.

Each formal scenario contains 100 original messages.

## Evidence Sources

- Figures 1A, 1B, 2A, 2B, and 2C were captured from
  recorded logs of automated verification experiments
  conducted on December 6, 2026, using 10 messages
  per scenario.
- Figure 3 was captured from the execution of
  test_security.py.
- Figure 4 was captured from the original formal
  700-message experimental evaluation.
- All screenshots represent actual project output.
- Simulated packet loss is random, so reproduced
  results may differ from the recorded results.
- Reliable delivery is not guaranteed under all
  network conditions.

