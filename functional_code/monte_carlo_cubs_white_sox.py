"""Monte Carlo simulation for a Cubs vs White Sox matchup.

The model is intentionally lightweight for a class project: it converts the
May 15-17, 2026 head-to-head run environment into per-team Poisson run rates,
shrinks those rates toward the weekend average to reduce overfitting, and then
runs repeated game simulations.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "prepared_data" / "cubs_white_sox_last_weekend_2026.csv"
DEFAULT_OUTPUT = ROOT / "results" / "cubs_white_sox_simulation_results.json"
DEFAULT_DISTRIBUTION = ROOT / "results" / "score_distribution_top_20.csv"
TEAM_NAMES = {"CHC": "Chicago Cubs", "CWS": "Chicago White Sox"}


def poisson_sample(lam: float, rng: random.Random) -> int:
    """Draw from a Poisson distribution using Knuth's algorithm."""
    threshold = math.exp(-lam)
    product = 1.0
    value = 0
    while product > threshold:
        value += 1
        product *= rng.random()
    return value - 1


def load_weekend_data(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError(f"No games found in {path}")
    return rows


def estimate_run_rates(rows: list[dict[str, str]], shrinkage_weight: float = 0.35) -> dict[str, float]:
    runs_by_team: dict[str, list[int]] = defaultdict(list)
    for row in rows:
        runs_by_team[row["away_team"]].append(int(row["away_runs"]))
        runs_by_team[row["home_team"]].append(int(row["home_runs"]))

    all_runs = [runs for team_runs in runs_by_team.values() for runs in team_runs]
    weekend_average = mean(all_runs)
    rates = {}
    for team, runs in runs_by_team.items():
        team_average = mean(runs)
        rates[team] = (1 - shrinkage_weight) * team_average + shrinkage_weight * weekend_average
    return rates


def simulate_matchup(rows: list[dict[str, str]], simulations: int, seed: int) -> dict[str, object]:
    rng = random.Random(seed)
    rates = estimate_run_rates(rows)
    teams = sorted(rates)
    if teams != ["CHC", "CWS"]:
        raise ValueError(f"Expected CHC and CWS data, found {teams}")

    wins = Counter()
    run_totals = Counter({team: 0 for team in teams})
    score_counts = Counter()

    for _ in range(simulations):
        scores = {team: poisson_sample(rates[team], rng) for team in teams}
        # Baseball cannot finish tied; approximate extra innings with a small
        # random tie-breaker while preserving the simulated regulation score.
        if scores["CHC"] == scores["CWS"]:
            winner = rng.choice(teams)
            scores[winner] += 1
        winner = "CHC" if scores["CHC"] > scores["CWS"] else "CWS"
        wins[winner] += 1
        for team in teams:
            run_totals[team] += scores[team]
        score_counts[(scores["CHC"], scores["CWS"])] += 1

    return {
        "input_games": len(rows),
        "simulations": simulations,
        "seed": seed,
        "run_rate_assumptions": {TEAM_NAMES[k]: round(v, 3) for k, v in rates.items()},
        "win_probabilities": {
            TEAM_NAMES[team]: round(wins[team] / simulations, 4) for team in teams
        },
        "average_simulated_runs": {
            TEAM_NAMES[team]: round(run_totals[team] / simulations, 3) for team in teams
        },
        "most_common_scores": [
            {
                "cubs_runs": chc,
                "white_sox_runs": cws,
                "frequency": count,
                "probability": round(count / simulations, 4),
            }
            for (chc, cws), count in score_counts.most_common(20)
        ],
    }


def write_distribution(summary: dict[str, object], path: Path) -> None:
    scores = summary["most_common_scores"]
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["cubs_runs", "white_sox_runs", "frequency", "probability"]
        )
        writer.writeheader()
        writer.writerows(scores)  # type: ignore[arg-type]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--distribution", type=Path, default=DEFAULT_DISTRIBUTION)
    parser.add_argument("--simulations", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = load_weekend_data(args.data)
    summary = simulate_matchup(rows, simulations=args.simulations, seed=args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.distribution.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    write_distribution(summary, args.distribution)
    print(json.dumps(summary["win_probabilities"], indent=2))
    print(f"Wrote {args.output.relative_to(ROOT)}")
    print(f"Wrote {args.distribution.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
