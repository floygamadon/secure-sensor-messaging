import socket
import random
import time
import json
import argparse

HOST = "127.0.0.1"
PORT = 5001

parser = argparse.ArgumentParser()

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
        socket.SOCK_STREAM
    )

    client.connect((HOST, PORT))

    sequence = 1
    total_sent = 0
    acknowledged_messages = 0

    start_time = time.monotonic()

    print("TCP Publisher started")
    print("Connected to server")
    print(f"Message count: {args.count}")
    print(f"Message interval: {args.interval} seconds")

    try:

        with client.makefile("r", encoding="utf-8") as reader:

            while sequence <= args.count:

                temperature = round(
                    random.uniform(20, 30), 2
                )

                message = {
                    "type": "PUBLISH",
                    "sensor_id": "sensor_1",
                    "topic": "temperature",
                    "sequence": sequence,
                    "value": temperature,
                    "timestamp": time.time()
                }

                data = json.dumps(message) + "\n"

                client.sendall(data.encode("utf-8"))

                total_sent += 1

                print(f"Sent sequence {sequence}")

                response = reader.readline()

                if not response:

                    print("Server disconnected")
                    break

                response = response.strip()

                print("Server response:", response)

                if response == "ACK":
                    acknowledged_messages += 1

                sequence += 1

                if sequence <= args.count:
                    time.sleep(args.interval)

        if sequence > args.count:
            print("\nExperiment completed.")

    except KeyboardInterrupt:

        print("\nTCP Publisher stopped manually.")

    finally:

        duration = time.monotonic() - start_time

        print("\n--- TCP Publisher Performance Summary ---")
        print(f"Requested messages: {args.count}")
        print(f"Original messages sent: {total_sent}")
        print(f"Application ACKs: {acknowledged_messages}")

        if total_sent > 0:

            ack_ratio = (
                acknowledged_messages / total_sent
            ) * 100

            print(f"ACK success ratio: {ack_ratio:.2f}%")

        print("TCP retransmissions: Not measured")
        print(f"Experiment duration: {duration:.3f} seconds")

        client.close()


if __name__ == "__main__":
    main()
