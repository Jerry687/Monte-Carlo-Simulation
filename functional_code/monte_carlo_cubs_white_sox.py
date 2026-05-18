"""Bayesian Monte Carlo simulation for a Cubs vs White Sox matchup.

This classroom model follows the approach discussed in activity: pick the
success metric first, build a simple run-score distribution, update it with the
available games, and repeatedly sample scores to estimate wins and losses.

The primary metric is win probability. Secondary outputs are average runs and
common score lines. The model uses a Gamma-Poisson Bayesian update for each
team's runs per game: a weak league-neutral prior is updated with the May
15-17, 2026 Cubs vs White Sox weekend scores, then each simulated game samples
from that posterior predictive scoring process.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "prepared_data" / "cubs_white_sox_last_weekend_2026.csv"
DEFAULT_OUTPUT = ROOT / "results" / "cubs_white_sox_simulation_results.json"
DEFAULT_DISTRIBUTION = ROOT / "results" / "score_distribution_top_20.csv"
TEAM_NAMES = {"CHC": "Chicago Cubs", "CWS": "Chicago White Sox"}
DEFAULT_PRIOR_RUNS_PER_GAME = 4.5
DEFAULT_PRIOR_GAME_WEIGHT = 5.0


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


def collect_team_runs(rows: list[dict[str, str]]) -> dict[str, list[int]]:
    runs_by_team: dict[str, list[int]] = defaultdict(list)
    for row in rows:
        runs_by_team[row["away_team"]].append(int(row["away_runs"]))
        runs_by_team[row["home_team"]].append(int(row["home_runs"]))
    return runs_by_team


def build_posterior_parameters(
    rows: list[dict[str, str]],
    prior_runs_per_game: float = DEFAULT_PRIOR_RUNS_PER_GAME,
    prior_game_weight: float = DEFAULT_PRIOR_GAME_WEIGHT,
) -> dict[str, dict[str, float]]:
    """Create Gamma posterior parameters for each team's scoring rate.

    For Poisson scoring with a Gamma(alpha, beta) prior on runs per game,
    observing total runs over n games gives Gamma(alpha + runs, beta + n).
    The prior is expressed in easy-to-explain baseball terms: an average team
    score and the number of games of prior information to use.
    """
    if prior_runs_per_game <= 0:
        raise ValueError("prior_runs_per_game must be positive")
    if prior_game_weight <= 0:
        raise ValueError("prior_game_weight must be positive")

    prior_alpha = prior_runs_per_game * prior_game_weight
    prior_beta = prior_game_weight
    posterior = {}
    for team, runs in collect_team_runs(rows).items():
        posterior_alpha = prior_alpha + sum(runs)
        posterior_beta = prior_beta + len(runs)
        posterior[team] = {
            "observed_games": float(len(runs)),
            "observed_runs": float(sum(runs)),
            "prior_alpha": prior_alpha,
            "prior_beta": prior_beta,
            "posterior_alpha": posterior_alpha,
            "posterior_beta": posterior_beta,
            "posterior_mean_runs_per_game": posterior_alpha / posterior_beta,
        }
    return posterior


def simulate_matchup(
    rows: list[dict[str, str]],
    simulations: int,
    seed: int,
    prior_runs_per_game: float = DEFAULT_PRIOR_RUNS_PER_GAME,
    prior_game_weight: float = DEFAULT_PRIOR_GAME_WEIGHT,
) -> dict[str, object]:
    if simulations <= 0:
        raise ValueError("simulations must be positive")

    rng = random.Random(seed)
    posterior = build_posterior_parameters(rows, prior_runs_per_game, prior_game_weight)
    teams = sorted(posterior)
    if teams != ["CHC", "CWS"]:
        raise ValueError(f"Expected CHC and CWS data, found {teams}")

    wins = Counter()
    run_totals = Counter({team: 0 for team in teams})
    score_counts = Counter()
    sampled_rate_totals = Counter({team: 0.0 for team in teams})

    for _ in range(simulations):
        scores = {}
        for team in teams:
            params = posterior[team]
            sampled_rate = rng.gammavariate(params["posterior_alpha"], 1 / params["posterior_beta"])
            sampled_rate_totals[team] += sampled_rate
            scores[team] = poisson_sample(sampled_rate, rng)

        # Baseball cannot finish tied; approximate extra innings with a small
        # random tie-breaker while preserving the sampled score distribution.
        if scores["CHC"] == scores["CWS"]:
            winner = rng.choice(teams)
            scores[winner] += 1
        winner = "CHC" if scores["CHC"] > scores["CWS"] else "CWS"
        wins[winner] += 1
        for team in teams:
            run_totals[team] += scores[team]
        score_counts[(scores["CHC"], scores["CWS"])] += 1

    return {
        "model": "Bayesian Gamma-Poisson posterior predictive Monte Carlo",
        "primary_success_metric": "win_probability",
        "secondary_metrics": ["average_simulated_runs", "most_common_scores"],
        "input_games": len(rows),
        "simulations": simulations,
        "seed": seed,
        "prior_assumptions": {
            "prior_runs_per_game": prior_runs_per_game,
            "prior_game_weight": prior_game_weight,
            "explanation": "Weak league-neutral scoring prior updated with the weekend series.",
        },
        "posterior_run_rate_assumptions": {
            TEAM_NAMES[team]: {
                key: round(value, 3) for key, value in posterior[team].items()
            }
            for team in teams
        },
        "average_sampled_run_rates": {
            TEAM_NAMES[team]: round(sampled_rate_totals[team] / simulations, 3)
            for team in teams
        },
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
    parser.add_argument("--prior-runs-per-game", type=float, default=DEFAULT_PRIOR_RUNS_PER_GAME)
    parser.add_argument("--prior-game-weight", type=float, default=DEFAULT_PRIOR_GAME_WEIGHT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = load_weekend_data(args.data)
    summary = simulate_matchup(
        rows,
        simulations=args.simulations,
        seed=args.seed,
        prior_runs_per_game=args.prior_runs_per_game,
        prior_game_weight=args.prior_game_weight,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.distribution.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    write_distribution(summary, args.distribution)
    print(json.dumps(summary["win_probabilities"], indent=2))
    print(f"Wrote {args.output.relative_to(ROOT)}")
    print(f"Wrote {args.distribution.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
