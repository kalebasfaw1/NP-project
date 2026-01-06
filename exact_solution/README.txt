MAX 3-SAT Exact Solution
========================

Author: Kaleb Asfaw
Date: December 3, 2025

IMPORTANCE/APPLICATIONS:
------------------------
Max-3SAT is important because it models situations where many constraints 
must be satisfied simultaneously, which occurs in a wide range of real-world problems. 
It is widely used in artificial intelligence for planning, reasoning, and 
decision-making under conflicting conditions. In electronic design automation, 
Max-3SAT helps with circuit verification, layout optimization, and fault detection. 
The problem also appears in software verification, scheduling, and timetabling, where it is often 
impossible to satisfy all constraints and the goal is to satisfy as many as possible.

USAGE:
------
To run all test cases:
  ./run_test_cases.sh

RUNTIME EXPECTATIONS:
--------------------
Due to exponential growth (2^n), runtime increases dramatically with problem size:
- n ≤ 12: Nearly instantaneous (< 0.1 seconds)
- n = 15: ~0.2 seconds
- n = 18: ~1-2 seconds  
- n = 20: ~10 seconds
- n = 22: ~30 seconds - 1 minute
- n = 24: ~5-15 minutes
- n = 28: ~20-40 minutes (NOT INCLUDED IN TESTS CASES)

