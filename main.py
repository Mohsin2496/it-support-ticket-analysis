"""Measure resolution times and identify missed service targets."""
import json
import sys
from pathlib import Path
from datetime import datetime
from statistics import median

TARGETS = {"P1": 60, "P2": 240}


def analyze(rows):
    durations = []
    late = []
    for row in rows:
        if row["resolved"] is None:
            continue
        start, end = [datetime.fromisoformat(row[k]) for k in ("opened", "resolved")]
        if not start.tzinfo or not end.tzinfo or end < start:
            raise ValueError("Check timestamps and UTC offsets")
        minutes = (end - start).total_seconds() / 60
        durations.append(minutes)
        if minutes > TARGETS[row["priority"]]:
            late.append(row["id"])
    n = len(durations)
    return {"closed": n, "open": len(rows) - n, "late_ids": late,
            "median_minutes": median(durations) if n else None,
            "on_time_percent": round(100*(n-len(late))/n, 1) if n else None}


if __name__ == "__main__":
    source = Path(sys.argv[1] if len(sys.argv) > 1 else "sample.json")
    rows = json.loads(source.read_text(encoding="utf-8"))
    print(json.dumps(analyze(rows), indent=2))
