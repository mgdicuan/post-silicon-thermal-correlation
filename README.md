# Post-Silicon Thermal Correlation

Starter repository structure for JMP-data analysis with both Python modules and Jupyter notebooks.

## Project Layout

- `data/raw/` - Original exported data files (read-only)
- `data/interim/` - Intermediate transformed datasets
- `data/processed/` - Final analysis-ready datasets
- `notebooks/` - Exploratory and reporting notebooks
- `src/` - Reusable Python analysis code
- `reports/` - Generated figures and written summaries
- `tests/` - Unit tests for core transforms

## Quick Start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Put source files in `data/raw/`.
4. Run notebooks in order:
   - `notebooks/01_data_overview.ipynb`
   - `notebooks/02_cleaning.ipynb`
   - `notebooks/03_correlation_analysis.ipynb`

## Notes for JMP Data

- Keep raw files unchanged in `data/raw/`.
- Export cleaned tables to `data/processed/` for reproducibility.
- Move reusable logic from notebooks into `src/` as functions.

## Testing

Run tests with:

```bash
pytest -q
```
