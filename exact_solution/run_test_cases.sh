#!/bin/bash

echo "Running MAX 3-SAT Exact Solution on All Test Cases"
echo "=================================================="

# Check if the main program exists
if [ ! -f "cs412_max3sat_exact.py" ]; then
    echo "Error: cs412_max3sat_exact.py not found!"
    exit 1
fi

# Create results directory
mkdir -p results

# Initialize summary file
SUMMARY_FILE="results/test_summary.txt"
echo "MAX 3-SAT Test Results Summary" > "$SUMMARY_FILE"
echo "Generated on: $(date)" >> "$SUMMARY_FILE"
echo "==============================" >> "$SUMMARY_FILE"
echo "" >> "$SUMMARY_FILE"

total_tests=0
successful_tests=0
failed_tests=0

echo ""
echo "Test Results:"
echo "-------------"

# Process test files in order by n value
for test_file in $(ls test_cases/n*m*.txt 2>/dev/null | sort -V); do
    if [ ! -f "$test_file" ]; then
        continue
    fi
    
    filename=$(basename "$test_file")
    
    # Skip the 20+ minute test case
    if [ "$filename" = "n28m70.txt" ]; then
        echo "Skipping $filename (20+ minute test case)"
        continue
    fi
    
    total_tests=$((total_tests + 1))
    echo -n "Testing $filename... "
    
    # Get problem size
    first_line=$(head -n 1 "$test_file")
    n_vars=$(echo "$first_line" | cut -d' ' -f1)
    n_clauses=$(echo "$first_line" | cut -d' ' -f2)
    
    # Run test
    output_file="results/${filename%.txt}_output.txt"
    start_time=$(date +%s.%N)
    
    if python3 cs412_max3sat_exact.py < "$test_file" > "$output_file" 2>&1; then
        end_time=$(date +%s.%N)
        runtime=$(echo "$end_time - $start_time" | bc 2>/dev/null || python3 -c "print($end_time - $start_time)")
        
        satisfied_clauses=$(head -n 1 "$output_file")
        
        # Format runtime
        if (( $(echo "$runtime < 1" | bc 2>/dev/null || echo 0) )); then
            runtime_str=$(printf "%.3fs" "$runtime")
        elif (( $(echo "$runtime < 60" | bc 2>/dev/null || echo 0) )); then
            runtime_str=$(printf "%.2fs" "$runtime")
        elif (( $(echo "$runtime < 3600" | bc 2>/dev/null || echo 0) )); then
            minutes=$(echo "$runtime / 60" | bc 2>/dev/null || python3 -c "print($runtime/60)")
            runtime_str=$(printf "%.1fm" "$minutes")
        else
            hours=$(echo "$runtime / 3600" | bc 2>/dev/null || python3 -c "print($runtime/3600)")
            runtime_str=$(printf "%.2fh" "$hours")
        fi
        
        echo "SUCCESS ($runtime_str) - Satisfied: $satisfied_clauses/$n_clauses"
        echo "$filename: n=$n_vars, m=$n_clauses, runtime=$runtime_str, satisfied=$satisfied_clauses/$n_clauses" >> "$SUMMARY_FILE"
        
        successful_tests=$((successful_tests + 1))
        
        # Stop if too long
        if (( $(echo "$runtime > 300" | bc 2>/dev/null || echo 0) )); then
            echo ""
            echo "Stopping after 5+ minute runtime..."
            break
        fi
    else
        echo "ERROR"
        echo "$filename: n=$n_vars, m=$n_clauses, ERROR" >> "$SUMMARY_FILE"
        failed_tests=$((failed_tests + 1))
    fi
done

# Summary
echo ""
echo "Test Summary:"
echo "============="
echo "Total tests run: $total_tests"
echo "Successful: $successful_tests"
echo "Failed: $failed_tests"
echo ""
echo "Results saved in: $SUMMARY_FILE"
