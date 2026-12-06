import os
import subprocess
import sys
import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]


def diff_features(base):
    out = subprocess.run(
        ["git", "diff", "--numstat", f"{base}...HEAD"],
        capture_output=True, text=True, check=True
    ).stdout

    files_changed = 0
    lines_changed = 0
    deps_updated = 0

    for line in out.strip().splitlines():
        if not line:
            continue
        added, deleted, path = line.split("\t")
        files_changed += 1
        if added != "-" and deleted != "-":
            lines_changed += int(added) + int(deleted)
            if path == "requirements.txt":
                deps_updated += int(added)

    commits_out = subprocess.run(
        ["git", "rev-list", "--count", "--since=7.days", "HEAD"],
        capture_output=True, text=True, check=True
    ).stdout.strip()
    author_recent_commits = int(commits_out) if commits_out else 1
    test_duration_trend = float(files_changed) * 0.5

    return {
        "files_changed": files_changed,
        "lines_changed": lines_changed,
        "deps_updated": deps_updated,
        "test_duration_trend": test_duration_trend,
        "author_recent_commits": author_recent_commits,
    }


feats = diff_features(sys.argv[1] if len(sys.argv) > 1 else "origin/main")
model = joblib.load("ml/model.joblib")
X_df = pd.DataFrame([feats])[FEATURES]
prob = float(model.predict_proba(X_df)[0][1])

if prob < 0.30:
    level = "LOW"
elif prob < 0.60:
    level = "MEDIUM"
else:
    level = "HIGH"

weights = model.coef_[0] if hasattr(model, "coef_") else model.feature_importances_
scores = [(abs(w * feats[f]), f, feats[f]) for w, f in zip(weights, FEATURES)]
scores.sort(reverse=True)
top2 = [f"- **{f}**: {val}" for _, f, val in scores[:2]]

summary = f"Build risk: **{level}** ({prob:.2%})\n\nTop 2 signals:\n" + "\n".join(top2) + "\n"
print(summary)

with open("risk_comment.md", "w") as f:
    f.write(summary)
with open("risk_level.txt", "w") as f:
    f.write(level + "\n")

gh_out = os.environ.get("GITHUB_OUTPUT")
if gh_out:
    with open(gh_out, "a") as f:
        f.write(f"level={level}\n")
