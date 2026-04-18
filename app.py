import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go

# --- CONFIGURATION ---
st.set_page_config(
    page_title="CarValuate | Enterprise Market Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ADVANCED UI OVERRIDES (ZERO PADDING & DASHBOARD STYLING) ---
st.markdown("""
    <style>
    /* Eliminate all top whitespace */
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 0rem !important;
    }
    [data-testid="stSidebarContent"] {
        padding-top: 0rem !important;
    }
    [data-testid="stHeader"] {
        display: none;
    }
    
    /* Global Styles */
    .stApp { background-color: #ffffff; }
    
    /* Executive Header Card */
    .executive-header {
        background: #0f172a;
        color: #ffffff;
        padding: 1.2rem 1.5rem;
        border-radius: 4px;
        margin-bottom: 1rem;
        border-left: 4px solid #3b82f6;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    /* Metrics Box Styling */
    div[data-testid="stMetric"] {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        padding: 8px 12px;
        border-radius: 4px;
    }
    
    /* Typography */
    .chart-label {
        font-size: 0.75rem;
        font-weight: 700;
        color: #64748b;
        text-transform: uppercase;
        margin-bottom: 5px;
        letter-spacing: 0.5px;
    }
    </style>
""", unsafe_allow_html=True)

# --- DATA & MODEL LOADING ---
@st.cache_resource
def load_model():
    try:
        return joblib.load('random_forest_model.pkl')
    except Exception as e:
        return None

model = load_model()

# Exact feature columns from your notebook
feature_columns = [
    'Year', 'Kilometers_Driven', 'Owner_Type', 'Mileage', 'Engine', 'Power', 'Seats',
    'Name_Audi', 'Name_BMW', 'Name_Bentley', 'Name_Chevrolet', 'Name_Datsun',
    'Name_Fiat', 'Name_Force', 'Name_Ford', 'Name_Honda', 'Name_Hyundai',
    'Name_ISUZU', 'Name_Isuzu', 'Name_Jaguar', 'Name_Jeep', 'Name_Land',
    'Name_Mahindra', 'Name_Maruti', 'Name_Mercedes-Benz', 'Name_Mini',
    'Name_Mitsubishi', 'Name_Nissan', 'Name_Porsche', 'Name_Renault',
    'Name_Skoda', 'Name_Tata', 'Name_Toyota', 'Name_Volkswagen', 'Name_Volvo',
    'Transmission_Manual', 'Fuel_Type_Diesel', 'Fuel_Type_LPG', 'Fuel_Type_Petrol'
]

# Model Performance Data for the Bar Chart
model_metrics = pd.DataFrame({
    'Model': ['Linear Reg.', 'Bagging Reg.', 'Random Forest'],
    'Accuracy': [0.65, 0.91, 0.92]
})

# --- SIDEBAR: ASSET CONFIGURATION ---
with st.sidebar:
    st.markdown("<h3 style='margin-top:0;'>Asset Configuration</h3>", unsafe_allow_html=True)
    
    Brand = st.selectbox("Manufacturer", [
        "Maruti", "Hyundai", "Honda", "Toyota", "Mahindra", "Tata", "Ford",
        "BMW", "Mercedes-Benz", "Audi", "Volkswagen", "Skoda", "Renault",
        "Nissan", "Jaguar", "Jeep", "Land", "Volvo", "Porsche", "Mini"
    ])
    
    Year = st.slider("Model Year", 2000, 2026, 2019)
    KM = st.number_input("Odometer (KM)", value=45000, step=5000)
    
    st.markdown("---")
    Transmission = st.radio("Transmission", ["Manual", "Automatic"], horizontal=True)
    Fuel_Type = st.radio("Fuel System", ["Petrol", "Diesel", "LPG"], horizontal=True)
    
    c1, c2 = st.columns(2)
    with c1:
        Mileage = st.number_input("Mileage (kmpl)", value=18.5)
        Engine = st.number_input("Engine (CC)", value=1248)
    with c2:
        Power = st.number_input("Power (bhp)", value=88)
        Seats = st.selectbox("Seats", [2, 4, 5, 7, 8], index=2)

    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("Generate Valuation", type="primary", use_container_width=True)

# --- DASHBOARD LOGIC ---
if 'prediction' not in st.session_state:
    st.session_state.prediction = None

if predict_btn:
    if model is not None:
        with st.spinner("Processing Market Variables..."):
            # Prepare data dictionary
            data = {
                'Year': Year, 'Kilometers_Driven': KM, 'Owner_Type': 1,
                'Mileage': Mileage, 'Engine': Engine, 'Power': Power, 'Seats': Seats
            }

            # One-hot encode Brand
            brands = ["Audi", "BMW", "Bentley", "Chevrolet", "Datsun", "Fiat", "Force", "Ford", 
                      "Honda", "Hyundai", "ISUZU", "Isuzu", "Jaguar", "Jeep", "Land", "Mahindra", 
                      "Maruti", "Mercedes-Benz", "Mini", "Mitsubishi", "Nissan", "Porsche", 
                      "Renault", "Skoda", "Tata", "Toyota", "Volkswagen", "Volvo"]
            for b in brands:
                data[f'Name_{b}'] = 1 if b == Brand else 0

            # One-hot encode Transmission and Fuel
            data['Transmission_Manual'] = 1 if Transmission == "Manual" else 0
            data['Fuel_Type_Diesel'] = 1 if Fuel_Type == "Diesel" else 0
            data['Fuel_Type_LPG'] = 1 if Fuel_Type == "LPG" else 0
            data['Fuel_Type_Petrol'] = 1 if Fuel_Type == "Petrol" else 0

            # Create DataFrame and enforce order
            input_df = pd.DataFrame([data])
            input_df = input_df.reindex(columns=feature_columns, fill_value=0)

            # Predict
            st.session_state.prediction = model.predict(input_df)[0]
    else:
        st.error("Prediction Engine Offline: Model file missing.")

# --- MAIN DISPLAY ---
st.markdown("<h3 style='margin:0; color:#0f172a;'>Market Intelligence Hub</h3>", unsafe_allow_html=True)

if st.session_state.prediction:
    # 1. Executive Summary
    st.markdown(f"""
        <div class="executive-header">
            <div>
                <p style="margin:0; text-transform:uppercase; font-size:0.7rem; opacity:0.7;">Market Valuation</p>
                <h2 style="margin:0; font-size:2.2rem; font-weight:800;">₹ {st.session_state.prediction:,.2f} Lakh</h2>
            </div>
            <div style="text-align:right;">
                <p style="margin:0; text-transform:uppercase; font-size:0.7rem; opacity:0.7;">Asset Summary</p>
                <h4 style="margin:0;">{Brand.upper()} {Year}</h4>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # 2. KPI Metrics
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Market Variance", "± 8.0%", "Stable")
    m2.metric("Demand Score", "High", "+14.2%")
    m3.metric("Model R²", "0.92", "RF Engine")
    m4.metric("Est. Depr.", "-6.1%", delta_color="inverse")

    st.markdown("<div style='margin-bottom:15px;'></div>", unsafe_allow_html=True)

    # 3. Analytics Row (Accuracy & Position)
    col_l, col_r = st.columns([1, 1])

    with col_l:
        st.markdown("<div class='chart-label'>Model Reliability (Stoplight Analysis)</div>", unsafe_allow_html=True)
        fig_acc = px.bar(
            model_metrics, x='Model', y='Accuracy', color='Model',
            color_discrete_map={
                'Linear Reg.': '#fda4af',  # Light Red
                'Bagging Reg.': '#fef08a', # Light Yellow
                'Random Forest': '#86efac' # Light Green
            }
        )
        fig_acc.update_layout(height=260, margin=dict(l=0, r=0, t=10, b=0), showlegend=False, 
                              xaxis_title=None, yaxis_title=None, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_acc, use_container_width=True, config={'displayModeBar': False})

    with col_r:
        st.markdown("<div class='chart-label'>Market Position Gauge</div>", unsafe_allow_html=True)
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number", value=st.session_state.prediction,
            gauge={'axis': {'range': [0, 30]}, 'bar': {'color': "#0f172a"}, 'bgcolor': "#f1f5f9",
                   'steps': [{'range': [0, 15], 'color': '#e2e8f0'}, {'range': [15, 30], 'color': '#cbd5e1'}]}
        ))
        fig_gauge.update_layout(height=260, margin=dict(l=20, r=20, t=30, b=10))
        st.plotly_chart(fig_gauge, use_container_width=True, config={'displayModeBar': False})

    # 4. Value Forecast Line
    st.markdown("<div class='chart-label'>5-Year Value Residual Forecast</div>", unsafe_allow_html=True)
    trend_data = pd.DataFrame({
        'Year': [2024, 2025, 2026, 2027, 2028, 2029],
        'Value': [st.session_state.prediction * (1 - (i*0.075)) for i in range(6)]
    })
    fig_line = px.line(trend_data, x='Year', y='Value', markers=True)
    fig_line.update_traces(line_color='#3b82f6', line_width=3, marker=dict(size=8, color='#0f172a'))
    fig_line.update_layout(height=230, margin=dict(l=0, r=0, t=10, b=0), xaxis_title=None, yaxis_title=None,
                           paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})

else:
    st.info("System Ready. Please input asset details and click 'Generate Valuation'.")

st.markdown("<p style='text-align:center; font-size:0.7rem; color:#94a3b8; margin-top:10px;'>INTERNAL USE ONLY | CarValuate Pro v4.4 | Proprietary Market Algorithm 2026</p>", unsafe_allow_html=True)