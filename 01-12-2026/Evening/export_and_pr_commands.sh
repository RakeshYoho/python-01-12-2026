jupyter nbconvert --to html --no-input notebooks/analysis.ipynb --output-dir reports --output report

git checkout -b feature/visualisations-report
git add .
git commit -m "Add visualisations, report, README and Streamlit page"
git push -u origin feature/visualisations-report