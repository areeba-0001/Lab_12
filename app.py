import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="BikeSense | Demand AI",
    page_icon="🚲",
    layout="wide",
    initial_sidebar_state="collapsed"
)

@st.cache_resource
def load_models():
    return joblib.load("model/models.joblib")

bundle = load_models()

# PREMIUM DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
      radial-gradient(ellipse at 10% 5%, #30205e 0%, transparent 38%),
      radial-gradient(ellipse at 90% 30%, #172b55 0%, transparent 35%),
      linear-gradient(135deg, #090d1d, #11152b 55%, #101c35);
    color: #ffffff;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    padding: 42px 35px;
    border-radius: 25px;
    background: linear-gradient(120deg, #5426a8, #354fc0, #087eaa);
    box-shadow: 0 15px 50px #05081788;
    margin-bottom: 30px;
    position: relative;
    overflow: hidden;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 900;
    margin: 0;
    letter-spacing: -1.5px;
}

.hero p {
    color: #e4e8ff;
    font-size: 16px;
    margin-top: 12px;
}

.tag {
    display: inline-block;
    background: #ffffff25;
    border: 1px solid #ffffff55;
    padding: 7px 15px;
    border-radius: 30px;
    color: white;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 16px;
}

.section-title {
    color: #ffffff;
    font-size: 23px;
    font-weight: 800;
    margin: 25px 0 15px 0;
}

.info-card {
    background: linear-gradient(145deg, #202747, #171d37);
    border: 1px solid #59628b66;
    border-radius: 18px;
    padding: 22px;
    min-height: 125px;
    box-shadow: 0 8px 25px #00000033;
}

.info-card h3 {
    color: #aeb9e9;
    font-size: 13px;
    margin: 0 0 12px 0;
}

.info-card h2 {
    color: white;
    font-size: 27px;
    font-weight: 800;
    margin: 0;
}

.info-card p {
    color: #aab4d7;
    font-size: 12px;
}

.result-card {
    background: linear-gradient(145deg, #22294c, #171d37);
    border: 1px solid #6573a566;
    border-radius: 20px;
    padding: 25px;
    min-height: 170px;
    box-shadow: 0 10px 30px #00000044;
}

.result-label {
    color: #b9c3e8;
    font-size: 14px;
    font-weight: 600;
}

.result-value {
    color: white;
    font-size: 38px;
    font-weight: 900;
    margin-top: 14px;
}

.alert-high {
    background: linear-gradient(120deg, #8e244e, #c03963);
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #ff8bb4;
    color: white;
    font-size: 19px;
    font-weight: 800;
}

.alert-normal {
    background: linear-gradient(120deg, #12634e, #16856c);
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #60e5b8;
    color: white;
    font-size: 19px;
    font-weight: 800;
}

div[data-testid="stForm"] {
    background: linear-gradient(145deg, #202747, #171d37);
    border: 1px solid #6573a566;
    border-radius: 22px;
    padding: 25px;
}

.stNumberInput label, .stSelectbox label {
    color: #e5e9ff !important;
    font-weight: 600 !important;
}

.stNumberInput input {
    background: #10172e !important;
    color: white !important;
    border-radius: 10px !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #10172e;
    color: white;
    border-radius: 10px;
}

.stButton button, div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(100deg, #8246e8, #3979ee) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    height: 52px;
    font-weight: 800 !important;
    font-size: 16px !important;
    box-shadow: 0 7px 22px #6549d855;
    transition: 0.3s;
}

.stButton button:hover, div[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 28px #6549d888;
}

.footer {
    text-align: center;
    color: #9da9cc;
    font-size: 12px;
    padding: 30px 0 10px 0;
}

div[data-testid="stAlert"] {
    border-radius: 13px;
}
</style>
""", unsafe_allow_html=True)

# HERO SECTION
st.markdown("""
<div class="hero">
    <div class="tag">✦ AI POWERED PREDICTION SYSTEM</div>
    <h1>🚲 BikeSense</h1>
    <p>Smart Bicycle Rental Demand Forecasting</p>
    <p>Predict hourly rentals. Detect demand risks. Make smarter decisions.</p>
</div>
""", unsafe_allow_html=True)

# TOP INFORMATION CARDS
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <h3>🤖 REGRESSION ENGINE</h3>
        <h2>Linear Regression</h2>
        <p>Estimates hourly bicycle rentals</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <h3>🧠 CLASSIFICATION ENGINE</h3>
        <h2>Random Forest</h2>
        <p>Detects high-demand situations</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <h3>🎯 DEMAND THRESHOLD</h3>
        <h2>100 Rentals</h2>
        <p>High demand alert threshold</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-title">⚡ Enter Your Rental Conditions</div>',
            unsafe_allow_html=True)

st.write("Provide the hourly details below to generate your AI prediction.")

# INPUT FORM
with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        hour = st.number_input(
            "🕒 Hour of Day",
            min_value=0,
            max_value=23,
            value=12,
            step=1,
            help="Enter an hour between 0 and 23."
        )

    with col2:
        weekday = st.number_input(
            "📅 Weekday",
            min_value=0,
            max_value=6,
            value=2,
            step=1,
            help="0 = Sunday and 6 = Saturday in this dataset."
        )

    holiday = st.selectbox(
        "🎉 Is this a Holiday?",
        options=[0, 1],
        format_func=lambda x: "Yes - Holiday" if x == 1 else "No - Regular Day"
    )

    submitted = st.form_submit_button(
        "✨ GENERATE AI PREDICTION",
        use_container_width=True
    )

# PREDICTION RESULTS
if submitted:
    input_data = pd.DataFrame(
        [[hour, weekday, holiday]],
        columns=bundle["features"]
    )

    estimate = float(bundle["regression_model"].predict(input_data)[0])
    prediction = int(bundle["classification_model"].predict(input_data)[0])

    estimate = max(0, estimate)

    st.markdown('<div class="section-title">📊 Your Prediction Results</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">🚲 EXPECTED BICYCLE RENTALS</div>
            <div class="result-value">{estimate:.0f}</div>
            <p style="color:#aab4d7;">Estimated rentals per hour</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">🎯 MODEL DECISION</div>
            <div class="result-value" style="font-size:27px;">
                {"HIGH DEMAND" if prediction == 1 else "NORMAL DEMAND"}
            </div>
            <p style="color:#aab4d7;">Random Forest Classification</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    if prediction == 1:
        st.markdown("""
        <div class="alert-high">
            ⚠️ HIGH DEMAND ALERT
            <div style="font-size:14px;font-weight:500;margin-top:8px;">
            The classifier predicts that demand may reach or exceed 100 rentals.
            Consider checking bicycle availability.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="alert-normal">
            ✅ NORMAL DEMAND
            <div style="font-size:14px;font-weight:500;margin-top:8px;">
            The classifier does not predict high demand for these conditions.
            </div>
        </div>
        """, unsafe_allow_html=True)

    if (estimate >= bundle["cutoff"]) != (prediction == 1):
        st.info(
            "The numerical estimate and classification alert differ. "
            "Regression predicts a quantity, while classification predicts "
            "a category. They have different objectives."
        )

    st.markdown('<div class="section-title">🔍 Prediction Summary</div>',
                unsafe_allow_html=True)

    st.write(f"**Hour:** {hour}:00")
    st.write(f"**Weekday:** {weekday}")
    st.write(f"**Holiday:** {'Yes' if holiday == 1 else 'No'}")
    st.write(f"**Cutoff:** {bundle['cutoff']} rentals per hour")

    st.caption(
        "Both predictions are generated using saved models. "
        "No model training takes place when you click Predict."
    )

# LIMITATIONS
st.markdown('<div class="section-title">ℹ️ About This Prediction</div>',
            unsafe_allow_html=True)

st.info(
    "This project uses Hour, Weekday and Holiday as input features. "
    "Weather conditions, seasons and other external factors are not included. "
    "Always verify actual bicycle availability before making operational decisions."
)

st.markdown("""
<div class="footer">
    BikeSense AI | Data Science Lab Project<br>
    Built with Python • Scikit-learn • Streamlit
</div>
""", unsafe_allow_html=True)
