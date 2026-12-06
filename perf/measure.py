import json
import sys
import time
import tracemalloc
from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]

tracemalloc.start()
times = []
for _ in range(200):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    times.append((time.perf_counter() - start) * 1000)

_, peak_bytes = tracemalloc.get_traced_memory()
tracemalloc.stop()

times.sort()
result = {
    "p95_ms": round(times[int(0.95 * 200) - 1], 3),
    "p99_ms": round(times[int(0.99 * 200) - 1], 3),
    "peak_mem_kb": round(peak_bytes / 1024.0, 2),
}

with open(sys.argv[1], "w") as f:
    json.dump(result, f, indent=2)
