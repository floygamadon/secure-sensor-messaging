
import argparse
import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime


ROOT = Path(__file__).resolve().parent.parent
PYTHON = sys.executable

EXPERIMENTS = [
    ("tcp_loss0", "tcp", None, 0),
    ("udp_best_effort_loss0", "udp", "best_effort", 0),
    ("udp_best_effort_loss10", "udp", "best_effort", 0.1),
    ("udp_best_effort_loss30", "udp", "best_effort", 0.3),
    ("udp_reliable_loss0", "udp", "reliable", 0),
    ("udp_reliable_loss10", "udp", "reliable", 0.1),
    ("udp_reliable_loss30", "udp", "reliable", 0.3),
]


def start_process(script, arguments, logfile, workdir):
    with open(logfile, "w") as output:
        return subprocess.Popen(
            [PYTHON, "-u", str(ROOT / script)] + arguments,
            cwd=workdir,
            stdout=output,
            stderr=subprocess.STDOUT
        )


def wait_until_ready(process, logfile, marker, timeout=15):
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:

        if process.poll() is not None:
            raise RuntimeError(
                f"Process exited unexpectedly. Check {logfile}"
            )

        if marker in logfile.read_text():
            return

        time.sleep(0.1)

    raise RuntimeError(
        f"Process not ready. Check {logfile}"
    )


def stop_process(process):
    if process is None or process.poll() is not None:
        return

    process.send_signal(signal.SIGINT)

    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.terminate()

        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def run_experiment(experiment, count, interval, workdir):

    name, protocol, mode, loss = experiment

    logs = workdir / "logs"

    server_log = logs / f"{name}_server.txt"
    subscriber_log = logs / f"{name}_subscriber.txt"
    publisher_log = logs / f"{name}_publisher.txt"

    server = None
    subscriber = None
    publisher = None

    print(f"\n=== Running {name} ===", flush=True)

    try:

        if protocol == "tcp":

            server = start_process(
                "server.py",
                [],
                server_log,
                workdir
            )

            wait_until_ready(
                server,
                server_log,
                "TCP Server running"
            )

            subscriber = start_process(
                "subscriber.py",
                ["--output", f"{name}.csv"],
                subscriber_log,
                workdir
            )

            wait_until_ready(
                subscriber,
                subscriber_log,
                "Server response: ACK"
            )

            publisher_script = "publisher.py"
            publisher_args = []

        else:

            server = start_process(
                "udp_server.py",
                ["--loss", str(loss)],
                server_log,
                workdir
            )

            wait_until_ready(
                server,
                server_log,
                "Secure UDP Server running"
            )

            subscriber = start_process(
                "udp_subscriber.py",
                ["--output", f"{name}.csv"],
                subscriber_log,
                workdir
            )

            wait_until_ready(
                subscriber,
                subscriber_log,
                "Server response: Verified ACK"
            )

            publisher_script = "udp_publisher.py"
            publisher_args = ["--mode", mode]

        publisher_args += [
            "--count", str(count),
            "--interval", str(interval)
        ]

        print("Server ready.", flush=True)
        print("Subscriber ready.", flush=True)
        print("Publisher running...", flush=True)

        publisher = start_process(
            publisher_script,
            publisher_args,
            publisher_log,
            workdir
        )

        timeout = count * (interval + 7) + 30

        exit_code = publisher.wait(timeout=timeout)

        if exit_code != 0:
            raise RuntimeError(
                f"Publisher failed. Check {publisher_log}"
            )

        if "Experiment completed." not in publisher_log.read_text():
            raise RuntimeError(
                f"Experiment incomplete. Check {publisher_log}"
            )

        # Allow remaining messages to reach the subscriber.
        time.sleep(1)

        if server.poll() is not None:
            raise RuntimeError("Server stopped unexpectedly.")

        if subscriber.poll() is not None:
            raise RuntimeError("Subscriber stopped unexpectedly.")

        print("Experiment completed.", flush=True)

    finally:

        stop_process(publisher)
        stop_process(subscriber)
        stop_process(server)

    print("Background processes stopped.", flush=True)
    print(f"Results: results/{name}.csv", flush=True)


def main():

    parser = argparse.ArgumentParser(
        description="Automated sensor messaging experiments"
    )

    parser.add_argument(
        "--quick",
        action="store_true",
        help="Run a short demonstration"
    )

    args = parser.parse_args()

    if args.quick:
        count = 10
        interval = 0.1
        run_type = "quick"
    else:
        count = 100
        interval = 0.5
        run_type = "full"

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    workdir = (
        ROOT / "backups" / "reproductions"
        / f"{run_type}_{timestamp}"
    )

    workdir.mkdir(parents=True, exist_ok=False)

    for folder in ["results", "logs", "figures"]:
        (workdir / folder).mkdir()

    print("=== Automated Experiment Runner ===")
    print(f"Run type: {run_type}")
    print(f"Messages per experiment: {count}")
    print(f"Message interval: {interval} seconds")
    print(f"Output directory: {workdir}")

    for experiment in EXPERIMENTS:

        run_experiment(
            experiment,
            count,
            interval,
            workdir
        )

    print("\n=== Generating Analysis ===")

    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"

    subprocess.run(
        [PYTHON, str(ROOT / "analyze_results.py")],
        cwd=workdir,
        env=env,
        check=True
    )

    print("\n=== All seven experiments completed ===")
    print(f"Output directory: {workdir}")
    print("Original experimental results preserved.")


if __name__ == "__main__":
    main()
