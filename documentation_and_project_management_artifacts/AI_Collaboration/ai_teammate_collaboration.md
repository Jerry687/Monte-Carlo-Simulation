# AI Teammate Collaboration Documentation

## Purpose
This document records how Generative AI was used as a co-developer for transparency, reproducibility, and reflection.

## Human Team Members
- Boqi Niu
- Feifan Liu
- Lixuan Xiao

## AI Teammate Role
The AI teammate helped draft and revise repository materials for the Cubs vs White Sox Monte Carlo simulation project. Its contributions included:

- Creating the required repository folder structure.
- Drafting Python scripts for data preparation and Monte Carlo simulation.
- Drafting README content and project-management artifacts.
- Revising the simulation approach to better align with class guidance about defining success metrics, Bayesian posterior scoring distributions, model granularity, and reproducibility.
- Running local checks and recording outputs.

## Human Collaboration and Review
The human team directed the project scope, provided assignment requirements, supplied class discussion notes, and requested revisions. Human review is required before submission to verify:

- The GitHub repository link is correct.
- The prepared data matches the intended Cubs vs White Sox weekend games.
- The model assumptions are acceptable for the class assignment.
- The project-management artifacts accurately represent the team's process.

## Reproducibility Notes
The generated code uses only the Python standard library. The default simulation command is:

```bash
python functional_code/monte_carlo_cubs_white_sox.py
```

The default settings are 10,000 simulations and random seed 42, which makes the included results reproducible.

## Reflection
Using AI accelerated setup, documentation drafting, and code iteration. The main risk is that AI-generated assumptions can look authoritative even when they need human validation. For that reason, the final project should be reviewed by the human team before submission, especially the model assumptions, data sources, and GitHub repository URL.
