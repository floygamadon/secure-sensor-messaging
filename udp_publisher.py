import socket
import random
import time
import argparse
import uuid

from cryptography.exceptions import InvalidTag
from security import encrypt_message, decrypt_message

HOST = "127.0.0.1"
PORT = 5002

TIMEOUT = 1.0
MAX_RETRIES = 5

parser = argparse.ArgumentParser()

parser.add_argument(
    "--mode",
    choices=["best_effort", "reliable"],
    default="best_effort"
)

args = parser.parse_args()


def main():
    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    client.settimeout(TIMEOUT)

    server_address = (HOST, PORT)
    session_id = uuid.uuid4().hex

    sequence = 1
    total_retries = 0
    failed_messages = 0

    print("Secure UDP Publisher started")
    print("Encryption: AES-256-GCM")
    print(f"Delivery mode: {args.mode}")

    try:
        while True:

            temperature = round(
                random.uniform(20, 30), 2
            )

            message = {
                "type": "PUBLISH",
                "sensor_id": "sensor_1",
                "session_id": session_id,
                "topic": "temperature",
                "sequence": sequence,
                "value": temperature,
                "timestamp": time.time(),
                "mode": args.mode
            }

            data = encrypt_message(message)

            if args.mode == "best_effort":

                client.sendto(data, server_address)

                print(f"Sent encrypted sequence {sequence}")

            else:

                acknowledged = False

                for attempt in range(MAX_RETRIES + 1):

                    if attempt > 0:
                        total_retries += 1
                        print(f"RETRY {attempt}: Sequence {sequence}")

                    client.sendto(data, server_address)

                    print(f"Sent encrypted sequence {sequence}")

                    deadline = time.monotonic() + TIMEOUT

                    while time.monotonic() < deadline:

                        try:
                            client.settimeout(
                                max(
                                    0.001,
                                    deadline - time.monotonic()
                                )
                            )

                            response, addr = client.recvfrom(4096)

                            if addr != server_address:
                                continue

                            ack = decrypt_message(response)

                            if not isinstance(ack, dict):
                                continue

                            if (
                                ack.get("type") == "ACK"
                                and ack.get("sequence") == sequence
                                and ack.get("session_id") == session_id
                            ):
                                print(f"Received verified ACK {sequence}")
                                acknowledged = True
                                break

                        except socket.timeout:
                            break

                        except (InvalidTag, ValueError, UnicodeError):
                            print("SECURITY: Invalid ACK rejected")
                            continue

                    if acknowledged:
                        break

                    print(f"TIMEOUT: Sequence {sequence}")

                if not acknowledged:
                    failed_messages += 1
                    print(f"FAILED: Sequence {sequence}")

            sequence += 1
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nSecure UDP Publisher stopped.")
        print(f"Total retries: {total_retries}")
        print(f"Failed messages: {failed_messages}")

    finally:
        client.close()


if __name__ == "__main__":
    main()
