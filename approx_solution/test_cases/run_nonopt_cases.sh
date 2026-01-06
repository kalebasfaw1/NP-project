#!/bin/bash
set -e  # fail on first error

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON=${PYTHON:-python3}
APPROX_SCRIPT="$ROOT_DIR/cs412_max3sat_approx.py"

run_case () {
    local file="$1"
    echo "====================================="
    echo "Running non-optimal case: $file"
    echo "-------------------------------------"
    $PYTHON "$APPROX_SCRIPT" < "$file"
    echo
}

# Only the non-opt test case
run_case "nonopt_1.txt"