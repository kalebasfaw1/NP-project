"""
Python code that provides the optimal solution for the max 3-SAT problem.

This implementation uses brute force by trying all possible variable 
assignments and selecting the one that satisfies the maximum number 
of clauses.

Author: Kaleb Asfaw
Date: December 1
"""

import sys
from itertools import product


def parse_input():
    lines = []
    for line in sys.stdin:
        lines.append(line.strip())
    
    n, m = map(int, lines[0].split())
    
    clauses = []
    for i in range(1, m + 1):
        literals = list(map(int, lines[i].split()))
        clauses.append(tuple(literals))
    
    return n, clauses


def is_clause_satisfied(clause, assignment):
    for literal in clause:
        var_num = abs(literal)
        var_value = assignment[var_num]
        
        # Positive = True
        # Negative = False
        if (literal > 0 and var_value) or (literal < 0 and not var_value):
            return True 
    
    return False 


def count_satisfied_clauses(clauses, assignment):
    count = 0
    for clause in clauses:
        if is_clause_satisfied(clause, assignment):
            count += 1
    return count


def solve_max3sat(n_variables, clauses):
    """
    Brute force method.
    """
    max_satisfied = 0
    best_assignment = {}
    
    for assignment_tuple in product([True, False], repeat=n_variables):
        assignment = {i + 1: assignment_tuple[i] for i in range(n_variables)}
        
        satisfied = count_satisfied_clauses(clauses, assignment)
        
        if satisfied > max_satisfied:
            max_satisfied = satisfied
            best_assignment = assignment.copy()
    
    return max_satisfied, best_assignment


def format_output(max_satisfied, assignment, n_variables):
    print(max_satisfied)
    for i in range(1, n_variables + 1):
        value = "T" if assignment[i] else "F"
        print(f"{i} {value}")


def main():
    n_variables, clauses = parse_input()
    max_satisfied, best_assignment = solve_max3sat(n_variables, clauses)
    format_output(max_satisfied, best_assignment, n_variables)

if __name__ == "__main__":
    main()


