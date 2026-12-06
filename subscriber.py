
import socket
import json
import time
import sys

HOST = "127.0.0.1"
PORT = 5001

TOPIC = sys.argv[1] if len(sys.argv) > 1 else "temperature"


def main():
    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    client.connect((HOST, PORT))

    print("Connected to server")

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

                print("----------------------------")
                print("Sensor:", message["sensor_id"])
                print("Topic:", message["topic"])
                print("Sequence:", message["sequence"])
                print("Value:", message["value"])
                print(f"Delay: {delay:.3f} ms")

    except KeyboardInterrupt:
        print("\nSubscriber stopped.")

    finally:
        client.close()


if __name__ == "__main__":
    main()
