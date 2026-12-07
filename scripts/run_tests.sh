#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

ROOT="$(pwd)"

if [ ! -x "$ROOT/venv/bin/python" ]; then
    echo "Please run bash scripts/setup.sh first."
    exit 1
fi

PYTHON="$ROOT/venv/bin/python"

echo "=== Security Test ==="

"$PYTHON" "$ROOT/test_security.py"

echo ""
echo "=== Metrics Test ==="

TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

cd "$TEMP_DIR"

"$PYTHON" "$ROOT/test_metrics.py"

"$PYTHON" - <<'PY'
import csv
import math

with open("results/test_metrics.csv") as file:
    rows = list(csv.DictReader(file))

assert len(rows) == 3

delays = [float(row["delay_ms"]) for row in rows]

assert math.isclose(min(delays), 5.2)
assert math.isclose(max(delays), 1005.3)
assert math.isclose(sum(delays) / len(delays), 339.6333333333333)

print("SUCCESS: All metrics assertions passed.")
PY

echo ""
echo "=== All tests passed ==="
