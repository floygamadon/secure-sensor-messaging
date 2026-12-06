
import socket
import random
import time
import json

HOST = "127.0.0.1"
PORT = 5001


def main():
    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    client.connect((HOST, PORT))

    print("Connected to server")

    sequence = 1

    try:
        with client.makefile("r", encoding="utf-8") as reader:
            while True:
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

                print("Sent:", message)

                response = reader.readline()

                if not response:
                    print("Server disconnected")
                    break

                print("Server response:", response.strip())

                sequence += 1

                time.sleep(2)

    except KeyboardInterrupt:
        print("\nPublisher stopped.")

    finally:
        client.close()


if __name__ == "__main__":
    main()
