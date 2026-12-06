import socket
import json
import time
import argparse

from metrics import MetricsLogger

HOST = "127.0.0.1"
PORT = 5001

parser = argparse.ArgumentParser()

parser.add_argument(
    "topic",
    nargs="?",
    default="temperature"
)

parser.add_argument(
    "--output",
    default="tcp_results.csv"
)

args = parser.parse_args()

TOPIC = args.topic


def main():

    logger = MetricsLogger(args.output)

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    client.connect((HOST, PORT))

    print("TCP Subscriber started")
    print("Connected to server")
    print(f"Output file: results/{args.output}")

    subscription = {
        "type": "SUBSCRIBE",
        "topic": TOPIC
    }

    data = json.dumps(subscription) + "\n"

    client.sendall(data.encode("utf-8"))

    print(f"Subscribing to: {TOPIC}")

    try:

        with client.makefile("r", encoding="utf-8") as reader:

            response = reader.readline().strip()

            print("Server response:", response)

            if response != "ACK":
                print("Subscription failed.")
                return

            while True:

                line = reader.readline()

                if not line:

                    print("Server disconnected")
                    break

                message = json.loads(line)

                delay = (
                    time.time() - message["timestamp"]
                ) * 1000

                logger.log_message(message, delay)

                print("----------------------------")
                print("Sensor:", message["sensor_id"])
                print("Topic:", message["topic"])
                print("Sequence:", message["sequence"])
                print("Value:", message["value"])
                print(f"Delay: {delay:.3f} ms")

    except KeyboardInterrupt:

        print("\nTCP Subscriber stopped.")

    finally:

        logger.print_summary()

        client.close()


if __name__ == "__main__":
    main()
