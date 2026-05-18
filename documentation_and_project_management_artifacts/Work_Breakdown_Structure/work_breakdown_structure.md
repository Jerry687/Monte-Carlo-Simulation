# Work Breakdown Structure

1. Project setup
   1. Create required root-level folders.
   2. Add README usage instructions.
   3. Organize data, functional code, supplementary code, results, and documentation.
2. Problem definition
   1. Define the primary success metric as win probability.
   2. Define secondary metrics as expected runs and common score outcomes.
   3. Document why a game-level model is sufficient for this assignment.
3. Data preparation
   1. Identify last-weekend Cubs vs White Sox games.
   2. Record scores, hits, errors, winners, and source URLs.
   3. Validate prepared CSV and generate a summary JSON.
4. Simulation model
   1. Load prepared CSV data.
   2. Convert a weak league-neutral scoring prior into Gamma-Poisson parameters.
   3. Update the prior with each team's weekend runs to create posterior scoring distributions.
   4. Simulate 10,000 games by sampling team run rates and scores.
   5. Resolve ties with an extra-inning tie-break approximation.
5. Results generation
   1. Save summary JSON.
   2. Save top score-distribution CSV.
   3. Document model assumptions and limitations.
6. Project management artifacts
   1. Functional specs.
   2. Work breakdown structure.
   3. Product backlog.
   4. Status log.
   5. Activity list.
   6. Roadmap.
