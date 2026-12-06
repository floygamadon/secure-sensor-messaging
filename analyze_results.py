import re
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


RESULTS_DIR = Path("results")
LOGS_DIR = Path("logs")
FIGURES_DIR = Path("figures")

FIGURES_DIR.mkdir(exist_ok=True)

EXPERIMENTS = [
    ("TCP", 0, "tcp_loss0"),
    ("UDP Best-Effort", 0, "udp_best_effort_loss0"),
    ("UDP Best-Effort", 10, "udp_best_effort_loss10"),
    ("UDP Best-Effort", 30, "udp_best_effort_loss30"),
    ("UDP Reliable", 0, "udp_reliable_loss0"),
    ("UDP Reliable", 10, "udp_reliable_loss10"),
    ("UDP Reliable", 30, "udp_reliable_loss30"),
]


def read_metric(log_text, label):
    pattern = rf"^{re.escape(label)}:\s*(\d+(?:\.\d+)?)"
    match = re.search(pattern, log_text, re.MULTILINE)

    if match:
        return float(match.group(1))

    return None


def analyze_experiment(protocol, loss, filename):
    csv_path = RESULTS_DIR / f"{filename}.csv"
    log_path = LOGS_DIR / f"{filename}_publisher.txt"

    df = pd.read_csv(csv_path)
    log_text = log_path.read_text()

    sent = read_metric(log_text, "Original messages sent")

    if sent is None or sent <= 0:
        raise ValueError(f"Invalid sent count: {log_path}")

    sent = int(sent)

    # Count unique messages instead of counting duplicates.
    unique_df = df.drop_duplicates(
        subset=["sensor_id", "topic", "sequence"]
    )

    received = len(unique_df)
    lost = sent - received
    pdr = received / sent * 100

    retries = read_metric(log_text, "Total retries")
    transmissions = read_metric(log_text, "Total transmissions")
    duration = read_metric(log_text, "Experiment duration")
    acks = read_metric(log_text, "Verified ACKs")

    if protocol == "TCP":
        acks = read_metric(log_text, "Application ACKs")

    return {
        "protocol": protocol,
        "loss_percent": loss,
        "messages_sent": sent,
        "messages_received": received,
        "messages_lost": lost,
        "pdr_percent": pdr,
        "average_latency_ms": unique_df["delay_ms"].mean(),
        "minimum_latency_ms": unique_df["delay_ms"].min(),
        "maximum_latency_ms": unique_df["delay_ms"].max(),
        "median_latency_ms": unique_df["delay_ms"].median(),
        "p95_latency_ms": unique_df["delay_ms"].quantile(0.95),
        "std_latency_ms": unique_df["delay_ms"].std(),
        "retransmissions": retries,
        "total_transmissions": transmissions,
        "verified_or_application_acks": acks,
        "duplicate_rows": len(df) - received,
        "duration_seconds": duration,
        "throughput_messages_per_second": (
            received / duration if duration else None
        ),
    }


def comparison_graph(summary, metric, ylabel, title, filename):
    udp = summary[summary["protocol"] != "TCP"]

    comparison = udp.pivot(
        index="loss_percent",
        columns="protocol",
        values=metric
    )

    ax = comparison.plot(
        kind="bar",
        figsize=(9, 5),
        rot=0
    )

    ax.set_xlabel("Simulated Packet Loss (%)")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(title="Delivery Mode")

    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f", padding=3)

    ax.margins(y=0.15)

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, dpi=300)
    plt.close()


def generate_graphs(summary):
    comparison_graph(
        summary,
        "pdr_percent",
        "Packet Delivery Ratio (%)",
        "Packet Delivery Ratio vs. Packet Loss",
        "packet_delivery_ratio.png"
    )

    comparison_graph(
        summary,
        "average_latency_ms",
        "Average Latency (ms)",
        "Average Latency vs. Packet Loss",
        "average_latency.png"
    )

    comparison_graph(
        summary,
        "retransmissions",
        "Number of Retransmissions",
        "Retransmissions vs. Packet Loss",
        "retransmissions.png"
    )

    comparison_graph(
        summary,
        "duration_seconds",
        "Duration (seconds)",
        "Experiment Duration vs. Packet Loss",
        "experiment_duration.png"
    )

    comparison_graph(
        summary,
        "throughput_messages_per_second",
        "Delivered Messages per Second",
        "Application Throughput vs. Packet Loss",
        "throughput.png"
    )

    baseline = summary[summary["loss_percent"] == 0]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(
        baseline["protocol"],
        baseline["average_latency_ms"]
    )

    plt.bar_label(bars, fmt="%.3f", padding=3)
    plt.ylabel("Average Latency (ms)")
    plt.title("Baseline Latency Comparison (0% Loss)")
    plt.grid(axis="y", alpha=0.3)
    plt.margins(y=0.15)
    plt.tight_layout()
    plt.savefig(
        FIGURES_DIR / "baseline_latency.png",
        dpi=300
    )
    plt.close()


def main():
    records = []

    for protocol, loss, filename in EXPERIMENTS:
        records.append(
            analyze_experiment(protocol, loss, filename)
        )

    summary = pd.DataFrame(records)

    summary.to_csv(
        RESULTS_DIR / "experiment_summary.csv",
        index=False,
        float_format="%.3f"
    )

    display_columns = [
        "protocol",
        "loss_percent",
        "messages_sent",
        "messages_received",
        "messages_lost",
        "pdr_percent",
        "average_latency_ms",
        "retransmissions",
        "duration_seconds",
    ]

    print("\n--- FINAL EXPERIMENT SUMMARY ---\n")

    print(
        summary[display_columns]
        .round(3)
        .to_string(index=False)
    )

    generate_graphs(summary)

    print("\nSummary saved to:")
    print("results/experiment_summary.csv")

    print("\nGraphs saved to:")
    print("figures/")

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()
