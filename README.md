# Marketing A/B Test — Conversion Lift & Significance

**Portfolio case study for freelance Python data analytics.**

> **Important:** Data in this repository is synthetic, intentionally generated for training and portfolio demonstration. This is an independent case study, **not** a previous paid client engagement. Conclusions are conditional on this fictional dataset.

## Business objective
A fictional e-commerce acquisition team randomly assigns visitors to control and treatment landing pages and needs a statistically responsible conversion comparison, confidence interval, sample ratio check and business recommendation.

## What the repository demonstrates
- Raw CSV exploration and data quality validation.
- Reproducible analysis with pandas, NumPy and statistical or predictive methods as appropriate.
- Visual reporting, quantitative KPIs and interpretation for nontechnical stakeholders.
- A narrated Jupyter notebook, reusable Python code and smoke tests.
- Generated charts in `visualizations/` and an executive report in `reports/results.md`.

## Run locally

```bash
python -m venv .venv
# Activate the virtual environment before installing dependencies
pip install -r requirements.txt
python -m src.analysis
pytest -q
jupyter lab
```

Open the notebook in `notebooks/` **with JupyterLab started at the repository root**.
All scripts use a fixed dataset and are reproducible. Source data is included in `data/`.

## Project structure

```text
data/             Input CSV and data dictionary
notebooks/        Business-led Jupyter case study
src/analysis.py   Reusable analysis code
visualizations/   Exported charts from the script
reports/          Methodology and computed executive findings
tests/            Input quality and invariants
requirements.txt  Python dependencies
```

## Ethics and limitations
Synthetic records are not representative of actual customers, properties, campaign audiences or financial markets. Reported findings illustrate a defensible workflow; external validity would require a properly sourced real dataset and domain-specific review.

**Author / repository owner:** [lmarantos-co](https://github.com/lmarantos-co). Licensed MIT.
