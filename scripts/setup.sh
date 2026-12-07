#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

echo "=== Secure Sensor Messaging Setup ==="

echo "Checking Python..."
python3 --version

echo "Creating virtual environment..."
python3 -m venv venv

source venv/bin/activate

echo "Installing dependencies..."
python -m pip install -r requirements.txt

echo "Checking dependencies..."
python -m pip check

echo "Checking encryption key..."

python - <<'PY'
import os
from pathlib import Path

key_file = Path("secret.key")

if not key_file.exists():
    fd = os.open(
        key_file,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL,
        0o600
    )
    with os.fdopen(fd, "wb") as file:
        file.write(os.urandom(32))
    print("New encryption key generated.")
else:
    print("Existing encryption key preserved.")

if key_file.stat().st_size != 32:
    raise ValueError("Invalid encryption key length.")

key_file.chmod(0o600)
PY

mkdir -p results logs figures screenshots

echo ""
echo "=== Setup completed successfully ==="
echo "Activate the environment with:"
echo "source venv/bin/activate"
