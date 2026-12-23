# Automated Data Quality Auditor

A reusable CSV profiling tool and lightweight Streamlit interface for finding common data quality issues before analysis.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python auditor.py
streamlit run app.py
```

## What it checks
- Dataset dimensions and duplicate rows.
- Column data types, missing values and unique counts.
- Numeric minimum, maximum and mean.
- Potential numeric outliers using the 1.5 × IQR rule.
- JSON report export.

## Try it
Run `python auditor.py` to generate a deliberately imperfect sample dataset and save a report under `reports/`. Or upload any CSV through the Streamlit app.

## Important
Outlier flags are statistical signals, not proof of incorrect data. Valid extreme values should not be deleted automatically. Domain-specific rules (for example, valid age ranges or allowed category values) should be defined with data owners.

## Extensions
Add schema contracts, date parsing checks, configurable validation rules, HTML reports and Great Expectations integration.
