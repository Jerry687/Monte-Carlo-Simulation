# Functional Specs: Cubs vs White Sox Monte Carlo Simulation

## Goal
Build a reproducible Monte Carlo simulation that estimates a Chicago Cubs vs Chicago White Sox win probability using the most recent weekend head-to-head data available on May 18, 2026.

## Data Scope
- Series: Cubs at White Sox, May 15-17, 2026.
- Data points: runs, hits, errors, winner, and source URL for each game.
- Source: MLB.com schedule pages for May 15, May 16, and May 17, 2026.

## Modeling Decision From Class Activity
The class discussion emphasized that the team must define the model purpose and success metric before choosing a level of baseball granularity. This project uses a simple game-level model rather than pitch-by-pitch or player-level states because the assignment can be answered with a transparent, reproducible model and limited data.

## Success Metrics
- Primary success metric: estimate the probability that the Cubs or White Sox win a simulated matchup.
- Secondary metrics: estimate expected runs for each team and identify the most common simulated score lines.
- Out-of-scope metrics: pitch-level accuracy, player-level injury effects, lineup optimization, betting-edge evaluation, and live-data latency.

## User Stories
1. As a student, I want prepared baseball data in a simple CSV so I can inspect the assumptions before running the model.
2. As a simulation user, I want one command that runs 10,000 trials so I can estimate each team's win probability.
3. As a reviewer, I want generated result files so I can evaluate the model output without rerunning the code.
4. As a project manager, I want artifacts documenting scope, tasks, activity, status, and roadmap.
5. As a model reviewer, I want the simulation method to explain why a simple Bayesian game-level model was chosen.

## Requirements
- The repository must follow the requested folder structure.
- The simulation must read from `prepared_data/` rather than embedding game scores in the model.
- The simulation must use a fixed random seed by default for reproducible results.
- The output must include win probabilities, average simulated runs, posterior run-rate assumptions, and common score outcomes.
- The run-scoring model must update prior scoring assumptions with the observed weekend data.
- The code must run with the Python standard library only.

## Acceptance Criteria
- Running `python supplementary_code/raw_data_processing/prepare_last_weekend_data.py` creates a summary JSON file in `prepared_data/`.
- Running `python functional_code/monte_carlo_cubs_white_sox.py` creates result JSON and score-distribution CSV files in `results/`.
- The README explains how to run the data preparation and simulation steps.
- Documentation artifacts exist for Functional Specs, WBS, Product Backlog, Status Log, Activity List, and Roadmap.
- Documentation identifies the primary success metric before describing simulation outputs.
