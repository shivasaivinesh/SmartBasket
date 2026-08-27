# 🛒 SmartBasket — Intelligent Product Recommendation System

A hackathon project that uses **Market Basket Analysis** and **FP-Growth** to recommend products that are frequently purchased together.

## Project flow

`Online Retail.xlsx` → Data Cleaning → Shopping Basket → FP-Growth → Association Rules → `recommendations.csv` → Streamlit Dashboard

## Run locally

1. Create/activate a Python virtual environment.
2. Install the analysis dependencies:

```powershell
pip install pandas openpyxl mlxtend
```

3. Put the UCI **Online Retail.xlsx** file inside `data/`.
4. Run:

```powershell
python analysis.py
```

This creates:

```text
data/recommendations.csv
```

5. Start the dashboard:

```powershell
streamlit run app.py
```

## GitHub + Streamlit Community Cloud

Do **not** upload the large `Online_Retail.xlsx` file to GitHub.

After running `analysis.py` locally, upload these files to your GitHub repository:

```text
app.py
requirements.txt
README.md
data/recommendations.csv
```

Then deploy `app.py` from the repository on Streamlit Community Cloud.

The deployed app only needs the small `recommendations.csv`; it does not rerun FP-Growth online.

## Hackathon features

- Data cleaning
- Market Basket Analysis
- FP-Growth frequent itemset mining
- Association rules
- Confidence and lift metrics
- Interactive cart-based recommendations
- Business insights for cross-selling and bundling
