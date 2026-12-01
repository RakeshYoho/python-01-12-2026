# Employee Data Analysis

Weekly project: cleaning (Part 1), visualisations and reporting (Part 2).

## Project structure
```
data/                    raw and cleaned CSVs
notebooks/analysis.ipynb
reports/figures/         saved charts
reports/report.html      exported report
reports/summary.md       one-page summary
app.py                   Streamlit bonus page
requirements.txt
```

## How to run
1. Clone the repo: `git clone <repo-url> && cd <repo>`
2. Create a virtual environment:
   `python -m venv venv && source venv/bin/activate` (Windows: `venv\Scripts\activate`)
3. Install dependencies: `pip install -r requirements.txt`
4. Open the notebook: `jupyter notebook notebooks/analysis.ipynb` and run all cells
   (figures are saved to `reports/figures/`)
5. Export the report:
   `jupyter nbconvert --to html notebooks/analysis.ipynb --output-dir reports --output report`
6. (Bonus) Run the dashboard: `streamlit run app.py`
