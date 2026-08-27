import pandas as pd
from mlxtend.frequent_patterns import fpgrowth, association_rules
from pathlib import Path

DATA_FILE = Path('data/Online_Retail.xlsx')
OUTPUT_FILE = Path('data/recommendations.csv')

print('Loading dataset...')
df = pd.read_excel(DATA_FILE)
print(f'Original data: {df.shape}')

df = df.dropna(subset=['Description'])
df = df[df['Quantity'] > 0]
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
df = df.drop_duplicates()

print(f'After cleaning: {df.shape}')
print(f"Transactions: {df['InvoiceNo'].nunique():,}")
print(f"Products: {df['Description'].nunique():,}")
print(f"Customers: {df['CustomerID'].nunique():,}")

basket = (
    df.groupby(['InvoiceNo', 'Description'])['Quantity']
      .sum()
      .unstack()
      .fillna(0)
)
basket = basket > 0
print(f'Basket created: {basket.shape}')

print('Running FP-Growth...')
frequent_itemsets = fpgrowth(
    basket,
    min_support=0.02,
    use_colnames=True
)
print(f'Frequent itemsets found: {len(frequent_itemsets):,}')

print('Generating association rules...')
rules = association_rules(
    frequent_itemsets,
    metric='confidence',
    min_threshold=0.30
)

rules['recommendation_score'] = rules['confidence'] * rules['lift']

# Convert frozensets into simple product names so the Streamlit app
# does not need mlxtend at runtime.
rows = []
for _, row in rules.sort_values('recommendation_score', ascending=False).iterrows():
    antecedents = list(row['antecedents'])
    consequents = list(row['consequents'])
    if len(antecedents) == 1 and len(consequents) >= 1:
        source = antecedents[0]
        for target in consequents:
            rows.append({
                'product': source,
                'recommendation': target,
                'confidence': float(row['confidence']),
                'lift': float(row['lift']),
                'score': float(row['recommendation_score'])
            })

recommendations = pd.DataFrame(rows)
recommendations = (
    recommendations
    .sort_values('score', ascending=False)
    .drop_duplicates(['product', 'recommendation'])
)

OUTPUT_FILE.parent.mkdir(exist_ok=True)
recommendations.to_csv(OUTPUT_FILE, index=False)

print(f'Recommendations saved to {OUTPUT_FILE}')
print(f'Recommendation rows: {len(recommendations):,}')
print('SUCCESS!')
