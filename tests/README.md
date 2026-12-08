# Verification

From the repository root, run `python3 -m unittest discover -s tests -v` and `python3 .github/scripts/validate_repo.py`.

[Page inventory](pdf-page-inventory/runs.md) and [slide mapping](pdf-slide-mapping/runs.md) were run in isolated working folders with the plugin loaded in Claude Code. The example folder contains both raw assistant responses. Each skill has two exact-output evals and six trigger examples.
