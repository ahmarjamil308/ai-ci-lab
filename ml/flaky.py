import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["fail"] = (df["result"] == "fail").astype(int)

results = []
for test, group in df.groupby("test"):
    flips = (group["fail"].diff().dropna() != 0).sum()
    rate = flips / (len(group) - 1)
    results.append((rate, test))

results.sort(reverse=True)
quarantine = []
for rate, test in results:
    print(f"{test}: flip rate = {rate:.2f}")
    if rate >= 0.20:
        quarantine.append(test)

with open("quarantine.txt", "w") as f:
    f.write("\n".join(quarantine) + ("\n" if quarantine else ""))
