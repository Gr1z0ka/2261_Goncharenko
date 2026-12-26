import sys

try:
    import numpy as np
except ImportError:
    np = None

def solve(n, m):
    S = n * m
    if S % 2 == 0 or n == 1 or m == 1:
        return 1
    a, b = (n, m) if n <= m else (m, n)
    t1 = (S - 1) // 2
    t2 = t1 + 1
    lo = (t1 + b - 2) // (b - 1)
    lo2 = (t2 + b - 2) // (b - 1)
    hi = a - 1
    if np is not None:
        while lo <= hi:
            end = min(lo + (1 << 20), hi + 1)
            us = np.arange(lo, end, dtype=np.int64)
            if ((t1 % us == 0) | ((us >= lo2) & (t2 % us == 0))).any():
                return 2
            lo = end
        return 3
    for u in range(lo, hi + 1):
        if t1 % u == 0 or (u >= lo2 and t2 % u == 0):
            return 2
    return 3

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    pos = 1
    for _ in range(t):
        n = int(data[pos]); m = int(data[pos + 1]); pos += 2
        out.append(str(solve(n, m)))
    sys.stdout.write('\n'.join(out) + '\n')

main()
