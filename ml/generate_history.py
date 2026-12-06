import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600

df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.uniform(-5.0, 20.0, n),
    "author_recent_commits": rng.integers(1, 30, n),
})

score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    + 0.08 * df["test_duration_trend"]
    + 0.05 * df["author_recent_commits"]
    - 4.5
    + rng.normal(0, 0.3, n)
)

probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

tests = ["test_a", "test_b", "test_c", "test_flaky_1", "test_flaky_2"]
probs = [0.0, 0.0, 0.0, 0.4, 0.35]
rows = []
for t, p in zip(tests, probs):
    for r in range(1, 21):
        res = "fail" if rng.random() < p else "pass"
        rows.append({"test": t, "run": r, "result": res})

pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
