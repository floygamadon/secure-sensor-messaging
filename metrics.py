import csv
import os
import time


class MetricsLogger:

    def __init__(self, filename):

        os.makedirs("results", exist_ok=True)

        self.filepath = os.path.join(
            "results", filename
        )

        self.received = 0
        self.delays = []
        self.sequences = set()

        with open(self.filepath, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "timestamp",
                "sensor_id",
                "topic",
                "sequence",
                "value",
                "delay_ms"
            ])

    def log_message(self, message, delay_ms):

        message_id = (
            message["sensor_id"],
            message.get("session_id", ""),
            message["topic"],
            message["sequence"]
        )

        if message_id in self.sequences:
            return

        self.sequences.add(message_id)
        self.received += 1
        self.delays.append(delay_ms)

        with open(self.filepath, "a", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                time.time(),
                message["sensor_id"],
                message["topic"],
                message["sequence"],
                message["value"],
                round(delay_ms, 3)
            ])

    def print_summary(self):

        print("\n--- Performance Summary ---")

        print(f"Messages received: {self.received}")

        if self.delays:

            average = sum(self.delays) / len(self.delays)

            print(f"Average latency: {average:.3f} ms")
            print(f"Minimum latency: {min(self.delays):.3f} ms")
            print(f"Maximum latency: {max(self.delays):.3f} ms")

        print(f"Results saved to: {self.filepath}")
