import socket
import time
import sys
from metrics import MetricsLogger

from cryptography.exceptions import InvalidTag
from security import encrypt_message, decrypt_message

HOST = "127.0.0.1"
PORT = 5002

TOPIC = sys.argv[1] if len(sys.argv) > 1 else "temperature"


def main():

    logger = MetricsLogger("udp_results.csv")

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    server_address = (HOST, PORT)

    client.settimeout(5)

    received = {}
    highest_sequence = {}

    try:

        subscription = {
            "type": "SUBSCRIBE",
            "topic": TOPIC
        }

        client.sendto(
            encrypt_message(subscription),
            server_address
        )

        print("Secure UDP Subscriber started")
        print("Encryption: AES-256-GCM")
        print(f"Subscribing to: {TOPIC}")

        response, addr = client.recvfrom(4096)

        if addr != server_address:
            print("SECURITY: Unexpected server address")
            return

        ack = decrypt_message(response)

        if (
            not isinstance(ack, dict)
            or ack.get("type") != "ACK"
            or ack.get("action") != "SUBSCRIBE"
            or ack.get("topic") != TOPIC
        ):
            print("Subscription failed.")
            return

        print("Server response: Verified ACK")

        client.settimeout(None)

        while True:

            data, addr = client.recvfrom(4096)

            if addr != server_address:
                continue

            try:
                message = decrypt_message(data)

            except (InvalidTag, ValueError, UnicodeError):
                print("SECURITY: Invalid message rejected")
                continue

            if not isinstance(message, dict):
                continue

            if message.get("type") != "PUBLISH":
                continue

            if message.get("topic") != TOPIC:
                continue

            try:
                sensor_id = message["sensor_id"]
                session_id = message["session_id"]
                sequence = message["sequence"]
                value = message["value"]
                timestamp = message["timestamp"]

                if (
                    not isinstance(sensor_id, str)
                    or not isinstance(session_id, str)
                    or not isinstance(sequence, int)
                    or not isinstance(timestamp, (int, float))
                ):
                    continue

            except KeyError:
                continue

            key = (sensor_id, session_id)

            seen = received.setdefault(key, set())

            if sequence in seen:
                print(f"DUPLICATE: Sequence {sequence}")
                continue

            if key in highest_sequence:

                previous = highest_sequence[key]

                if sequence > previous + 1:
                    print(
                        f"GAP DETECTED: "
                        f"{previous + 1} to {sequence - 1}"
                    )

                elif sequence < previous:
                    print(f"OUT OF ORDER: Sequence {sequence}")

            seen.add(sequence)

            highest_sequence[key] = max(
                highest_sequence.get(key, sequence),
                sequence
            )

            delay = (
                time.time() - timestamp
            ) * 1000

            logger.log_message(message, delay)

            print("----------------------------")
            print(f"Sensor: {sensor_id}")
            print(f"Topic: {message['topic']}")
            print(f"Sequence: {sequence}")
            print(f"Value: {value}")
            print(f"Delay: {delay:.3f} ms")
            print("Security: VERIFIED")

    except socket.timeout:
        print("Server did not respond.")

    except (InvalidTag, ValueError, UnicodeError):
        print("SECURITY: Invalid subscription response")

    except KeyboardInterrupt:
        print("\nSecure UDP Subscriber stopped.")
        logger.print_summary()

    finally:

        disconnect = {
            "type": "DISCONNECT",
            "topic": TOPIC
        }

        try:
            client.sendto(
                encrypt_message(disconnect),
                server_address
            )

        finally:
            client.close()


if __name__ == "__main__":
    main()
