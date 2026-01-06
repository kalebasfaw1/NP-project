#!/bin/bash
# Run several test cases for cs412_max3sat_approx.py

set -e  # fail on first error

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON=${PYTHON:-python3}
APPROX_SCRIPT="$ROOT_DIR/cs412_max3sat_approx.py"

run_case () {
    local file="$1"
    echo "====================================="
    echo "Running test case: $file"
    echo "-------------------------------------"
    $PYTHON "$APPROX_SCRIPT" < "$file"
    echo
}

# Run all your main test cases (excluding the non-opt example or include it if you want)
run_case "small_1.txt"
run_case "small_2.txt"
run_case "random_1.txt"
run_case "run_nonopt_cases.sh"

echo "All test cases finished."