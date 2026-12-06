import socket
import random
import argparse
from cryptography.exceptions import InvalidTag
from security import encrypt_message, decrypt_message

HOST = "127.0.0.1"
PORT = 5002

subscribers = {}
received_messages = set()

parser = argparse.ArgumentParser()
parser.add_argument("--loss", type=float, default=0)
args = parser.parse_args()

if not 0 <= args.loss <= 1:
    parser.error("--loss must be between 0 and 1")


def main():
    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    server.bind((HOST, PORT))

    print(f"Secure UDP Server running on {HOST}:{PORT}")
    print("Encryption: AES-256-GCM")
    print(f"Simulated loss: {args.loss * 100}%")

    try:
        while True:
            data, addr = server.recvfrom(4096)

            try:
                message = decrypt_message(data)

            except (InvalidTag, ValueError, UnicodeError):
                print(f"SECURITY: Invalid message rejected from {addr}")
                continue

            if not isinstance(message, dict):
                continue

            message_type = message.get("type")
            topic = message.get("topic")

            if not isinstance(topic, str) or not topic:
                continue

            if message_type == "SUBSCRIBE":

                subscribers.setdefault(topic, set()).add(addr)

                ack = {
                    "type": "ACK",
                    "action": "SUBSCRIBE",
                    "topic": topic
                }

                server.sendto(
                    encrypt_message(ack),
                    addr
                )

                print(f"{addr} subscribed to {topic}")

            elif message_type == "PUBLISH":

                sequence = message.get("sequence")
                sensor_id = message.get("sensor_id")
                session_id = message.get("session_id")
                mode = message.get("mode", "best_effort")

                if (
                    not isinstance(sequence, int)
                    or not isinstance(sensor_id, str)
                    or not isinstance(session_id, str)
                ):
                    continue

                if random.random() < args.loss:
                    print(f"SIMULATED LOSS: Sequence {sequence}")
                    continue

                message_id = (
                    sensor_id,
                    session_id,
                    sequence
                )

                if message_id in received_messages:
                    print(f"DUPLICATE: Sequence {sequence}")

                else:
                    received_messages.add(message_id)

                    print(f"Verified sequence {sequence}")

                    for subscriber in subscribers.get(
                        topic, set()
                    ):
                        server.sendto(
                            data,
                            subscriber
                        )

                        print(f"Forwarded encrypted sequence {sequence}")

                if mode == "reliable":

                    ack = {
                        "type": "ACK",
                        "session_id": session_id,
                        "sequence": sequence
                    }

                    server.sendto(
                        encrypt_message(ack),
                        addr
                    )

                    print(f"Sent encrypted ACK {sequence}")

            elif message_type == "DISCONNECT":

                for clients in subscribers.values():
                    clients.discard(addr)

                print(f"Subscriber disconnected: {addr}")

    except KeyboardInterrupt:
        print("\nSecure UDP Server stopped.")

    finally:
        server.close()


if __name__ == "__main__":
    main()
