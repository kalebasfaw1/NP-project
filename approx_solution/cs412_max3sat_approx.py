"""
Python code that provides an approximate solution for the max 3-SAT problem.

This implementation uses a WalkSAT style randomized local search
algorithm. Instead of checking all variable assignments,
it repeatedly performs random restarts and locally flips variable
assignments to increase the number of satisfied clauses.

Author: Jeremy Semelfort
Date: December 1
"""
import random


def read_input():
    f = input().split()
    if not f:
        return 0, 0, []
    n, m = map(int, f)
    cls = [tuple(map(int, input().split())) for _ in range(m)]
    return n, m, cls


def sat_clause(cl, A):
    for lit in cl:
        v = lit if lit > 0 else -lit
        val = A[v]
        if lit < 0:
            val = not val
        if val:
            return True
    return False


def main():
    n, m, clauses = read_input()
    if n == 0:
        print(0)
        return

    random.seed(0)

    # build occurrence lists
    occ = [[] for _ in range(n + 1)]
    for i, (a, b, c) in enumerate(clauses):
        occ[abs(a)].append(i)
        occ[abs(b)].append(i)
        occ[abs(c)].append(i)

    BEST = -1
    BEST_A = None

    # choose parameters using instance size
    if m < 1000:
        restarts, steps, noise = 20, 4 * m, 0.3
    elif m < 5000:
        restarts, steps, noise = 10, 2 * m, 0.4
    else:
        # big instances
        restarts, steps, noise = 5, 1 * m, 0.5

    # cache functions
    randrange = random.randrange
    randchoice = random.choice
    rand = random.random
    sat_clause_local = sat_clause
    clauses_local = clauses
    occ_local = occ

    for _ in range(restarts):
        A = [False] + [bool(random.getrandbits(1)) for _ in range(n)]

        # evaluate all clauses once
        sat = [False] * m
        sc = 0
        for i in range(m):
            s = sat_clause_local(clauses_local[i], A)
            sat[i] = s
            if s:
                sc += 1

        if sc > BEST:
            BEST, BEST_A = sc, A[:]

        # local search
        for _ in range(steps):
            if sc == m:
                break

            # pick unsat clause
            ci = None
            for _ in range(40):
                r = randrange(m)
                if not sat[r]:
                    ci = r
                    break
            if ci is None:
                for j in range(m):
                    if not sat[j]:
                        ci = j
                        break
            if ci is None:
                break

            clause = clauses_local[ci]
            v1, v2, v3 = abs(clause[0]), abs(clause[1]), abs(clause[2])
            vars3 = (v1, v2, v3)

            # choose var
            if rand() < noise:

                vflip = randchoice(vars3)
            else:
                # pick the var with best delta
                bestv = v1
                bestd = -10**9
                for v in vars3:
                    new_val = not A[v]
                    d = 0
                    for cj in occ_local[v]:
                        old = sat[cj]
                        a, b, c = clauses_local[cj]
                        new_sat = False
                        for lit in (a, b, c):
                            w = abs(lit)
                            val = new_val if w == v else A[w]
                            if lit < 0:
                                val = not val
                            if val:
                                new_sat = True
                                break
                        if old and not new_sat:
                            d -= 1
                        elif not old and new_sat:
                            d += 1
                    if d > bestd:
                        bestd = d
                        bestv = v
                vflip = bestv

            # apply flip
            A[vflip] = not A[vflip]
            for cj in occ_local[vflip]:
                old = sat[cj]
                new_sat = sat_clause_local(clauses_local[cj], A)
                if old != new_sat:
                    sat[cj] = new_sat
                    sc += 1 if new_sat else -1

            if sc > BEST:
                BEST, BEST_A = sc, A[:]

    print(BEST)
    for i in range(1, n + 1):
        print(i, "T" if BEST_A[i] else "F")


if __name__ == "__main__":
    main()
