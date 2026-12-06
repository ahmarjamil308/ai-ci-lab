import json
import os
import sys

with open("perf/baseline.json") as f:
    base = json.load(f)
with open("perf/current.json") as f:
    curr = json.load(f)

limits = {
    "p95_ms": float(os.getenv("MAX_P95_REGRESSION", "0.10")),
    "p99_ms": float(os.getenv("MAX_P99_REGRESSION", "0.20")),
    "peak_mem_kb": float(os.getenv("MAX_MEM_REGRESSION", "0.15")),
}

failed = False
for metric, limit in limits.items():
    b_val, c_val = base[metric], curr[metric]
    ratio = (c_val - b_val) / b_val if b_val > 0 else 0
    print(f"{metric}: base={b_val}, curr={c_val} ({ratio:.1%}, max={limit:.0%})")
    if ratio > limit:
        print(f"FAIL: {metric} exceeded threshold!")
        failed = True

if failed:
    sys.exit(1)
print("Performance OK")
