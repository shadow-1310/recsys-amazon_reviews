# Repository Guidelines

## Project Structure & Module Organization
- `model.py`: LightGCN training/evaluation on MovieLens; writes `lightgcn1_model.pth`, `loss_curve.png`, `recall_precision.png`.
- `eda.py`, `eda_optim.py`: Amazon Reviews EDA and optimized multi-threaded parsing of `.json.gz` files.
- `.venv/`: optional local virtual environment. No packaging/requirements files yet.
- External data is referenced under `/mnt/storage/...` (see configuration tips).

## Build, Test, and Development Commands
- Create env: `python3 -m venv .venv && source .venv/bin/activate`
- Install libs: `pip install torch torch-geometric pandas numpy scipy scikit-learn tqdm seaborn matplotlib networkx`
- Run LightGCN: `python model.py` (expects MovieLens CSVs at `/mnt/storage/movielens/ml-latest-small/`).
- Run EDA: `python eda.py` or `python eda_optim.py` (expects Amazon review data under `/mnt/storage/data/recsys_data/amazon_reviews/`).

## Coding Style & Naming Conventions
- Follow PEP 8: 4-space indent, `snake_case` for functions/variables, `PascalCase` for classes.
- Add docstrings and type hints for new/modified functions.
- Keep modules focused; prefer small, testable helpers when refactoring logic out of notebooks/scripts.

## Testing Guidelines
- No formal suite yet. If adding reusable logic, include `pytest` tests under `tests/` named `test_*.py`.
- Keep tests fast and deterministic; use tiny CSV/json samples or fixtures.
- Run tests: `pytest -q` (after `pip install pytest`).

## Commit & Pull Request Guidelines
- Commits: clear, imperative messages (e.g., "Add BPR loss computation", "Refactor EDA parsing").
- PRs: include what/why, run steps, expected outputs (e.g., updated `loss_curve.png`), and any data path assumptions.
- Link issues/TODOs and add before/after metrics where relevant (e.g., recall@20).

## Security & Configuration Tips
- Do not commit datasets, checkpoints, or large images; add these to `.gitignore` if you initialize git.
- Parameterize data roots via env vars, e.g., `export DATA_ROOT=/mnt/storage` and use `os.getenv("DATA_ROOT")` instead of hardcoded paths.
- Validate file existence and fail fast with clear messages before long runs.

