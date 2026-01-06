#!/usr/bin/env python3
"""
Parse results/test_summary.txt and plot empirical runtime vs input size.
X axis labels: (n, m)
Y axis: wall-clock runtime in seconds (log and linear available)

Output: runtime_plot.png in this directory
"""
import re
from pathlib import Path
import matplotlib.pyplot as plt

RESULTS_FILE = Path('results/test_summary.txt')
OUT_PNG = Path('runtime_plot.png')

# Only include these cases in the final graph (n,m)
ALLOWED_CASES = {(8, 20), (16, 80), (22, 60)}

if not RESULTS_FILE.exists():
    print('Results file not found:', RESULTS_FILE)
    raise SystemExit(1)

lines = RESULTS_FILE.read_text().splitlines()
entries = []
for ln in lines:
    ln = ln.strip()
    if not ln or ln.startswith('MAX') or ln.startswith('Generated') or ln.startswith('='):
        continue
    # Expect format: filename: n=5, m=10, runtime=0.251s, satisfied=10/10
    m = re.search(r'n\s*=\s*(\d+),\s*m\s*=\s*(\d+),\s*runtime\s*=\s*([0-9.]+)s', ln)
    if not m:
        continue
    n = int(m.group(1))
    mc = int(m.group(2))
    runtime = float(m.group(3))
    if (n, mc) in ALLOWED_CASES:
        entries.append(((n, mc), runtime))

# Sort by the order of ALLOWED_CASES (ascending n then m)
entries.sort(key=lambda x: (x[0][0], x[0][1]))

if not entries:
    print('No matching entries found in', RESULTS_FILE, 'for cases', sorted(ALLOWED_CASES))
    raise SystemExit(1)

labels = [f"({n},{m})" for (n,m), _ in entries]
runtimes = [rt for _, rt in entries]

# Plot
plt.figure(figsize=(10,6))
plt.plot(labels, runtimes, marker='o', linewidth=2)
plt.xlabel('Input size (n,m)')
plt.ylabel('Runtime (seconds)')
plt.title('Empirical wall-clock runtime vs input size')
plt.grid(alpha=0.3)

# Annotate points with runtime values
for i, rt in enumerate(runtimes):
    if rt < 60:
        txt = f"{rt:.2f}s"
    else:
        txt = f"{rt/60:.2f}m"
    plt.annotate(txt, (labels[i], runtimes[i]), textcoords='offset points', xytext=(0,8), ha='center')

plt.tight_layout()
OUT_PNG.write_bytes(plt.savefig(OUT_PNG) or b'')
print('Wrote', OUT_PNG)

# Also save a log-scale version
plt.yscale('log')
OUT_PNG_LOG = Path('runtime_plot_log.png')
plt.savefig(OUT_PNG_LOG)
print('Wrote', OUT_PNG_LOG)
