import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title='Swiggy vs Zomato Performance Predictor',
    page_icon='🍽️',
    layout='wide',
)

# Model load karein
bundle = joblib.load('swiggy_zomato_bundle.pkl')
model = bundle['model']
columns = bundle['columns']
defaults = bundle['defaults']

st.title('🍽️ Swiggy vs Zomato Restaurant Performance Predictor')
st.write(
    'Restaurant ke key business metrics dalein aur dekhein kaunsa platform'
    ' better perform kar raha hai.'
)

col1, col2 = st.columns(2)

with col1:
    st.subheader('🟠 Swiggy Metrics')
    swiggy_orders = st.number_input(
        'Swiggy Monthly Orders', min_value=0, value=1400
    )
    swiggy_rev = st.number_input(
        'Swiggy Monthly Revenue (INR)', min_value=0.0, value=490000.0
    )
    swiggy_profit = st.number_input(
        'Swiggy Net Profit (INR)', value=115000.0
    )
    swiggy_comm = st.slider('Swiggy Commission (%)', 5.0, 40.0, 22.0)
    swiggy_share = st.slider('Swiggy Market Share (%)', 0.0, 100.0, 58.0)

with col2:
    st.subheader('🔴 Zomato Metrics')
    zomato_orders = st.number_input(
        'Zomato Monthly Orders', min_value=0, value=950
    )
    zomato_rev = st.number_input(
        'Zomato Monthly Revenue (INR)', min_value=0.0, value=332500.0
    )
    zomato_profit = st.number_input('Zomato Net Profit (INR)', value=72000.0)
    zomato_comm = st.slider('Zomato Commission (%)', 5.0, 40.0, 24.0)
    zomato_share = 100.0 - swiggy_share
    st.info(f'Zomato Market Share (Auto-calculated): **{zomato_share:.1f}%**')

if st.button('Predict Better Platform 🚀', type='primary'):
    # Default values se row taiyar karein aur user inputs update karein
    input_data = defaults.copy()
    input_data.update({
        'swiggy_estimated_monthly_orders': swiggy_orders,
        'zomato_estimated_monthly_orders': zomato_orders,
        'swiggy_estimated_monthly_revenue_inr': swiggy_rev,
        'zomato_estimated_monthly_revenue_inr': zomato_rev,
        'swiggy_estimated_net_profit_inr': swiggy_profit,
        'zomato_estimated_net_profit_inr': zomato_profit,
        'swiggy_platform_commission_pct': swiggy_comm,
        'zomato_platform_commission_pct': zomato_comm,
        'swiggy_market_share_pct': swiggy_share,
        'zomato_market_share_pct': zomato_share,
    })

    df_input = pd.DataFrame([input_data])[columns]
    pred = model.predict(df_input)[0]
    probs = model.predict_proba(df_input)[0]

    st.divider()
    st.success(f'### 🏆 Result: **{pred}**')

    # Confidence probabilities dikhayein
    prob_df = pd.DataFrame({
        'Platform Outcome': model.classes_,
        'Confidence (%)': [round(p * 100, 2) for p in probs],
    })
    st.bar_chart(prob_df.set_index('Platform Outcome'))
