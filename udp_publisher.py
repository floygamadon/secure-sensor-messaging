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

parser.add_argument(
    "--count",
    type=int,
    default=100
)

parser.add_argument(
    "--interval",
    type=float,
    default=2.0
)

args = parser.parse_args()

if args.count <= 0:
    parser.error("--count must be greater than zero")

if args.interval < 0:
    parser.error("--interval cannot be negative")


def main():

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    client.settimeout(TIMEOUT)

    server_address = (HOST, PORT)
    session_id = uuid.uuid4().hex

    sequence = 1
    total_sent = 0
    total_retries = 0
    failed_messages = 0
    acknowledged_messages = 0

    start_time = time.monotonic()

    print("Secure UDP Publisher started")
    print("Encryption: AES-256-GCM")
    print(f"Delivery mode: {args.mode}")
    print(f"Message count: {args.count}")
    print(f"Message interval: {args.interval} seconds")

    try:

        while sequence <= args.count:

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
                total_sent += 1

                print(f"Sent encrypted sequence {sequence}")

            else:

                acknowledged = False

                for attempt in range(MAX_RETRIES + 1):

                    client.sendto(data, server_address)

                    if attempt == 0:
                        total_sent += 1
                    else:
                        total_retries += 1
                        print(
                            f"RETRY {attempt}: Sequence {sequence}"
                        )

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

                                print(
                                    f"Received verified ACK {sequence}"
                                )

                                acknowledged = True
                                acknowledged_messages += 1
                                break

                        except socket.timeout:
                            break

                        except (
                            InvalidTag,
                            ValueError,
                            UnicodeError
                        ):
                            print("SECURITY: Invalid ACK rejected")
                            continue

                    if acknowledged:
                        break

                    print(f"TIMEOUT: Sequence {sequence}")

                if not acknowledged:

                    failed_messages += 1

                    print(f"FAILED: Sequence {sequence}")

            sequence += 1

            if sequence <= args.count:
                time.sleep(args.interval)

        print("\nExperiment completed.")

    except KeyboardInterrupt:

        print("\nSecure UDP Publisher stopped manually.")

    finally:

        duration = time.monotonic() - start_time

        print("\n--- Publisher Performance Summary ---")
        print(f"Delivery mode: {args.mode}")
        print(f"Requested messages: {args.count}")
        print(f"Original messages sent: {total_sent}")
        print(f"Total retries: {total_retries}")
        print(f"Total transmissions: {total_sent + total_retries}")

        if args.mode == "reliable":

            print(f"Verified ACKs: {acknowledged_messages}")
            print(f"Failed messages: {failed_messages}")

            if total_sent > 0:

                ack_ratio = (
                    acknowledged_messages / total_sent
                ) * 100

                print(f"ACK success ratio: {ack_ratio:.2f}%")

        else:

            print("Verified ACKs: N/A")
            print("Failed messages: Unknown (best-effort)")

        print(f"Experiment duration: {duration:.3f} seconds")

        client.close()


if __name__ == "__main__":
    main()
