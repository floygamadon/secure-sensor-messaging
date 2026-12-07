#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

if [ ! -x venv/bin/python ]; then
    echo "Please run bash scripts/setup.sh first."
    exit 1
fi

if [ ! -f secret.key ]; then
    echo "Encryption key missing."
    echo "Please run bash scripts/setup.sh first."
    exit 1
fi

venv/bin/python -u scripts/run_experiments.py "$@"
