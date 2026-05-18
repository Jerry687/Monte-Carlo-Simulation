# Monte Carlo Simulation: Cubs vs White Sox

Week 8 activity repository for a Monte Carlo simulation of the Chicago Cubs vs Chicago White Sox using last weekend's head-to-head data.

> GitHub repo link: add your group repository URL here after pushing this branch to GitHub.

## Repository Organization

```text
Root/
├── functional_code/
├── prepared_data/
├── documentation_and_project_management_artifacts/
│   ├── Functional_Specs/
│   ├── Work_Breakdown_Structure/
│   ├── Product_Backlog/
│   ├── Status_Log/
│   ├── Activity_List/
│   └── Roadmap/
├── results/
└── supplementary_code/
    └── raw_data_processing/
```

## Data Used

The prepared data file uses the Cubs at White Sox weekend series immediately before Monday, May 18, 2026:

| Date | Result | Source |
| --- | --- | --- |
| 2026-05-15 | Cubs 10, White Sox 5 | <https://www.mlb.com/schedule/2026-05-15> |
| 2026-05-16 | White Sox 8, Cubs 3 | <https://www.mlb.com/schedule/2026-05-16> |
| 2026-05-17 | White Sox 9, Cubs 8 | <https://www.mlb.com/schedule/2026-05-17> |

Prepared CSV: `prepared_data/cubs_white_sox_last_weekend_2026.csv`.

## Model Summary

The simulation estimates each team's run-scoring rate from the weekend series, shrinks each team rate toward the overall weekend scoring environment, and runs 10,000 games with Poisson scoring. Tied simulated regulation scores are resolved with a random extra-inning tie-breaker.

Because this is based on only three games, the results should be interpreted as a classroom simulation exercise rather than a production forecast or betting model.

## How to Run

Use Python 3.10+; no third-party dependencies are required.

```bash
python supplementary_code/raw_data_processing/prepare_last_weekend_data.py
python functional_code/monte_carlo_cubs_white_sox.py
```

Optional arguments:

```bash
python functional_code/monte_carlo_cubs_white_sox.py --simulations 50000 --seed 123
```

## Current Results

With 10,000 simulations and seed 42:

- Chicago Cubs win probability: 47.81%
- Chicago White Sox win probability: 52.19%
- Average simulated Cubs runs: 7.08
- Average simulated White Sox runs: 7.308

Generated outputs:

- `prepared_data/cubs_white_sox_last_weekend_summary.json`
- `results/cubs_white_sox_simulation_results.json`
- `results/score_distribution_top_20.csv`

## Project Management Artifacts

- `documentation_and_project_management_artifacts/Functional_Specs/functional_specs.md`
- `documentation_and_project_management_artifacts/Work_Breakdown_Structure/work_breakdown_structure.md`
- `documentation_and_project_management_artifacts/Product_Backlog/product_backlog.md`
- `documentation_and_project_management_artifacts/Status_Log/status_log.md`
- `documentation_and_project_management_artifacts/Activity_List/activity_list.md`
- `documentation_and_project_management_artifacts/Roadmap/roadmap.md`
