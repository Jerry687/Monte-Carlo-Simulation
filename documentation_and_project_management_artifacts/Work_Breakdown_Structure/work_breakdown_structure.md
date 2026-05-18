# Work Breakdown Structure

1. Project setup
   1. Create required root-level folders.
   2. Add README usage instructions.
   3. Organize data, functional code, supplementary code, results, and documentation.
2. Data preparation
   1. Identify last-weekend Cubs vs White Sox games.
   2. Record scores, hits, errors, winners, and source URLs.
   3. Validate prepared CSV and generate a summary JSON.
3. Simulation model
   1. Load prepared CSV data.
   2. Estimate team run rates from weekend scoring data.
   3. Apply shrinkage toward the weekend run environment.
   4. Simulate 10,000 games with Poisson scoring.
   5. Resolve ties with an extra-inning tie-break approximation.
4. Results generation
   1. Save summary JSON.
   2. Save top score-distribution CSV.
   3. Document model assumptions and limitations.
5. Project management artifacts
   1. Functional specs.
   2. Work breakdown structure.
   3. Product backlog.
   4. Status log.
   5. Activity list.
   6. Roadmap.
