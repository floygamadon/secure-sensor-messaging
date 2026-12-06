
import socket
import threading
import json

HOST = "127.0.0.1"
PORT = 5001

subscribers = {}
lock = threading.Lock()


def handle_client(conn, addr):
    print(f"Client connected: {addr}")

    try:
        with conn.makefile("r", encoding="utf-8") as reader:
            for line in reader:
                try:
                    message = json.loads(line)
                except json.JSONDecodeError:
                    conn.sendall(b"ERROR: Invalid JSON\n")
                    continue

                message_type = message.get("type")
                topic = message.get("topic")

                if message_type == "SUBSCRIBE":
                    with lock:
                        if topic not in subscribers:
                            subscribers[topic] = set()

                        conn.sendall(b"ACK\n")
                        subscribers[topic].add(conn)

                    print(f"{addr} subscribed to {topic}")

                elif message_type == "PUBLISH":
                    print(f"Received: {message}")

                    data = (json.dumps(message) + "\n").encode("utf-8")

                    with lock:
                        for subscriber in list(
                            subscribers.get(topic, set())
                        ):
                            try:
                                subscriber.sendall(data)
                                print(f"Forwarded to {topic} subscriber")

                            except OSError:
                                subscribers[topic].discard(subscriber)

                    conn.sendall(b"ACK\n")

                else:
                    conn.sendall(b"ERROR: Unknown message type\n")

    except OSError as error:
        print(f"Connection error: {error}")

    finally:
        with lock:
            for clients in subscribers.values():
                clients.discard(conn)

        conn.close()
        print(f"Client disconnected: {addr}")


def main():
    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind((HOST, PORT))
    server.listen(10)

    print(f"TCP Server running on {HOST}:{PORT}")

    try:
        while True:
            conn, addr = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(conn, addr),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server.close()


if __name__ == "__main__":
    main()
