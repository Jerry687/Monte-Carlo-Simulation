"""Validate and summarize the prepared Cubs vs White Sox weekend data.

The scores were manually prepared from MLB.com schedule pages for May 15-17,
2026 because the classroom deliverable expects a stable prepared-data file in
this repository.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "prepared_data" / "cubs_white_sox_last_weekend_2026.csv"
OUTPUT = ROOT / "prepared_data" / "cubs_white_sox_last_weekend_summary.json"


def main() -> None:
    with INPUT.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError(f"No rows found in {INPUT}")

    team_stats: dict[str, dict[str, float]] = defaultdict(
        lambda: {"games": 0, "runs": 0, "hits": 0, "errors": 0, "wins": 0}
    )

    for row in rows:
        for prefix in ("away", "home"):
            team = row[f"{prefix}_team"]
            team_stats[team]["games"] += 1
            team_stats[team]["runs"] += int(row[f"{prefix}_runs"])
            team_stats[team]["hits"] += int(row[f"{prefix}_hits"])
            team_stats[team]["errors"] += int(row[f"{prefix}_errors"])
        team_stats[row["winner"]]["wins"] += 1

    summary = {"series_games": len(rows), "teams": {}}
    for team, stats in team_stats.items():
        games = stats["games"]
        summary["teams"][team] = {
            "games": games,
            "wins": stats["wins"],
            "runs_per_game": round(stats["runs"] / games, 3),
            "hits_per_game": round(stats["hits"] / games, 3),
            "errors_per_game": round(stats["errors"] / games, 3),
        }

    OUTPUT.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
