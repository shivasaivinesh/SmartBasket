import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title='SmartBasket',
    page_icon='🛒',
    layout='wide'
)

st.title('🛒 SmartBasket')
st.subheader('Intelligent Product Recommendation System')
st.write(
    'Select products in your shopping cart and discover products that '
    'customers frequently purchased together.'
)

RULE_FILE = Path('data/recommendations.csv')

@st.cache_data

def load_rules():
    if not RULE_FILE.exists():
        return pd.DataFrame(columns=['product', 'recommendation', 'confidence', 'lift', 'score'])
    return pd.read_csv(RULE_FILE)

rules = load_rules()

if rules.empty:
    st.error('No recommendation data found. Run analysis.py first, then place data/recommendations.csv in this project.')
    st.stop()

products = sorted(rules['product'].dropna().unique())

c1, c2, c3 = st.columns(3)
c1.metric('Products with recommendations', f'{len(products):,}')
c2.metric('Recommendation pairs', f'{len(rules):,}')
c3.metric('Average confidence', f"{rules['confidence'].mean():.1%}")

st.divider()
st.header('🛍️ Build Your Shopping Cart')
selected = st.multiselect('Select products:', products, max_selections=5)

if st.button('🔮 Get Smart Recommendations', type='primary'):
    if not selected:
        st.warning('Please select at least one product.')
    else:
        recs = rules[rules['product'].isin(selected)].copy()
        recs = recs[~recs['recommendation'].isin(selected)]
        recs = recs.sort_values('score', ascending=False).drop_duplicates('recommendation').head(5)

        st.divider()
        st.header('🤖 Smart Recommendations')
        if recs.empty:
            st.info('No strong recommendation was found for this selection.')
        else:
            for _, row in recs.iterrows():
                a, b, c = st.columns([2, 1, 1])
                a.success(f"🛒 {row['recommendation']}")
                b.write(f"Confidence: {row['confidence']:.1%}")
                c.write(f"Lift: {row['lift']:.2f}")

st.divider()
st.header('💡 Business Insights')
st.markdown('''
- **Cross-sell:** recommend complementary products.
- **Bundles:** group frequently purchased products.
- **Personalization:** suggest products based on the current cart.
- **Promotions:** target products with strong associations.
- **Revenue:** encourage larger basket sizes.
''')

st.caption('SmartBasket • Market Basket Analysis using FP-Growth')
