import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Project paths
project_dir = Path(__file__).resolve().parent
ml_dir = project_dir / "machine_learning"

# Load data and model
df = pd.read_csv(
    project_dir / "dataset" / "final_hospital_dataset.csv"
)

model = joblib.load(
    ml_dir / "random_forest_model.pkl"
)

features = pd.read_csv(
    ml_dir / "X_features.csv"
)

# Page configuration
st.set_page_config(
    page_title="Hospital Rush-Hour Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Navigation state
if "page" not in st.session_state:
    st.session_state.page = "Home"


# Custom styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700;9..144,800&family=DM+Sans:wght@400;500;600;700&display=swap');

:root {
    --forest: #1F4D3A;
    --forest-dark: #0F2B20;
    --forest-mid: #2F6B50;
    --sage: #A3B18A;
    --sage-light: #E8EEE7;
    --mint: #CFE8D5;
    --coral: #E4572E;
    --white: #FFFFFF;
    --ink: #17302A;
    --muted: #5B7266;
}

/* Base */
html, body, [class*="css"], .stApp {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(900px 500px at 100% -10%, rgba(163,177,138,0.45), transparent 60%),
        radial-gradient(700px 400px at -10% 110%, rgba(207,232,213,0.9), transparent 60%),
        #EEF3EC;
    color: var(--ink);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 2.5rem;
}

/* Headings */
h1, h2, h3 {
    font-family: 'Fraunces', serif !important;
    color: var(--forest-dark) !important;
    letter-spacing: -0.01em;
}

h1 {
    font-weight: 800 !important;
    font-size: clamp(30px, 3.4vw, 44px) !important;
}

h3 {
    font-weight: 700 !important;
    padding-left: 14px;
    border-left: 5px solid var(--coral);
    margin-top: 1.4rem !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0F2B20 0%, #1F4D3A 100%);
    border-right: 3px solid var(--sage);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h3 {
    color: white !important;
    border-left: none;
    padding-left: 0;
}

section[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.18);
}

section[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.18);
    justify-content: flex-start;
    text-align: left;
    box-shadow: none;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background: var(--sage);
    border-color: var(--sage);
    transform: translateX(4px);
}

section[data-testid="stSidebar"] .stButton > button:hover * {
    color: var(--forest-dark) !important;
}

/* Hero */
.hero-badge {
    display: inline-block;
    background: var(--forest);
    color: white;
    font-weight: 600;
    font-size: 14px;
    padding: 7px 16px;
    border-radius: 999px;
    margin-bottom: 18px;
    animation: fadeUp 0.7s ease-out;
}

.hero-title {
    font-family: 'Fraunces', serif;
    font-size: clamp(36px, 4.4vw, 62px);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.02em;
    color: var(--forest-dark);
    animation: fadeUp 0.9s ease-out;
}

.hero-title span {
    background: linear-gradient(90deg, var(--forest-mid), var(--coral));
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 18px;
    line-height: 1.65;
    color: var(--muted);
    margin-top: 18px;
    max-width: 480px;
    animation: fadeUp 1.1s ease-out;
}

.hero-subtitle b {
    color: var(--forest);
}

/* Heartbeat line (the one signature moment) */
.pulse-wrap {
    margin: 22px 0 6px 0;
    max-width: 480px;
}

.pulse-line {
    fill: none;
    stroke: var(--coral);
    stroke-width: 3;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-dasharray: 600;
    stroke-dashoffset: 600;
    animation: drawPulse 2.6s ease-out 0.4s forwards, glow 2.4s ease-in-out 3s infinite;
}

/* Hero image */
div[data-testid="stImage"] img {
    height: 430px;
    width: 100%;
    object-fit: cover;
    border-radius: 26px;
    border: 6px solid white;
    box-shadow: 14px 14px 0 var(--sage), 0 24px 50px rgba(15,43,32,0.28);
    animation: imageReveal 1.2s ease-out;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--forest) 0%, var(--forest-mid) 100%);
    color: white;
    border: none;
    border-radius: 14px;
    min-height: 50px;
    font-weight: 700;
    font-size: 16px;
    box-shadow: 0 6px 16px rgba(31,77,58,0.28);
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, var(--coral) 0%, #F08A4B 100%);
    color: white;
    transform: translateY(-3px);
    box-shadow: 0 10px 22px rgba(228,87,46,0.35);
}

.stButton > button:active {
    transform: translateY(0);
}

.stButton > button:focus-visible {
    outline: 3px solid var(--sage);
    outline-offset: 2px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: white;
    padding: 22px 24px;
    border-radius: 18px;
    border-left: 6px solid var(--coral);
    box-shadow: 0 8px 22px rgba(15,43,32,0.10);
}

div[data-testid="stMetricLabel"] p {
    color: var(--muted);
    font-weight: 600;
    font-size: 15px;
}

div[data-testid="stMetricValue"] {
    font-family: 'Fraunces', serif;
    font-weight: 800;
    color: var(--forest-dark);
    font-size: 38px;
}

/* Forms */
div[data-testid="stForm"] {
    background: white;
    padding: 30px;
    border-radius: 22px;
    border: 2px solid var(--sage);
    box-shadow: 0 14px 34px rgba(15,43,32,0.12);
}

div[data-baseweb="select"] > div {
    border-radius: 12px;
    border-color: var(--sage);
    background-color: #F6F9F5;
}

div[data-baseweb="select"] > div:hover {
    border-color: var(--forest);
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 14px;
    border: none;
    box-shadow: 0 4px 14px rgba(15,43,32,0.08);
}

/* Charts */
div[data-testid="stVegaLiteChart"],
div[data-testid="stArrowVegaLiteChart"] {
    background: white;
    padding: 16px;
    border-radius: 18px;
    box-shadow: 0 8px 22px rgba(15,43,32,0.08);
}

hr {
    border-color: rgba(31,77,58,0.15) !important;
}

/* Insight banner */
.insight {
    display: flex;
    align-items: center;
    gap: 14px;
    background: linear-gradient(135deg, var(--forest) 0%, var(--forest-mid) 100%);
    color: white;
    padding: 16px 22px;
    border-radius: 16px;
    margin: 12px 0 8px 0;
    box-shadow: 0 8px 20px rgba(31,77,58,0.25);
    font-size: 17px;
}

.insight .icon {
    font-size: 26px;
}

.insight b {
    color: #FFD9A8;
}

/* Prediction result */
.result-card {
    margin-top: 22px;
    text-align: center;
    padding: 34px 20px;
    border-radius: 24px;
    background: linear-gradient(135deg, var(--forest-dark) 0%, var(--forest) 60%, var(--forest-mid) 100%);
    color: white;
    box-shadow: 0 18px 40px rgba(15,43,32,0.32);
    animation: popIn 0.6s cubic-bezier(.2,1.3,.4,1);
}

.result-label {
    font-size: 16px;
    color: var(--mint);
    font-weight: 600;
}

.result-number {
    font-family: 'Fraunces', serif;
    font-size: clamp(64px, 9vw, 108px);
    font-weight: 800;
    line-height: 1;
    margin: 8px 0;
    color: white;
}

.result-unit {
    font-size: 20px;
    color: #FFD9A8;
    font-weight: 600;
}

/* Animations */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(18px); }
    to   { opacity: 1; transform: translateY(0); }
}

@keyframes imageReveal {
    from { opacity: 0; transform: scale(0.95); }
    to   { opacity: 1; transform: scale(1); }
}

@keyframes drawPulse {
    to { stroke-dashoffset: 0; }
}

@keyframes glow {
    0%, 100% { filter: drop-shadow(0 0 0 rgba(228,87,46,0)); }
    50%      { filter: drop-shadow(0 0 6px rgba(228,87,46,0.8)); }
}

@keyframes popIn {
    from { opacity: 0; transform: scale(0.9); }
    to   { opacity: 1; transform: scale(1); }
}

@media (prefers-reduced-motion: reduce) {
    * { animation: none !important; transition: none !important; }
    .pulse-line { stroke-dashoffset: 0; }
}

</style>
""", unsafe_allow_html=True)


# Sidebar navigation
with st.sidebar:

    st.markdown("# 🏥 DHQ Hospital")
    st.markdown("### Attock")
    st.markdown("---")

    if st.button("⌂  Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()

    if st.button("▤  Patient Analysis", use_container_width=True):
        st.session_state.page = "Analysis"
        st.rerun()

    if st.button("✚  Patient Prediction", use_container_width=True):
        st.session_state.page = "Prediction"
        st.rerun()

    st.markdown("---")
    st.caption("Hospital Rush-Hour Project")
    st.caption("Academic Demonstration")


# =========================
# HOME PAGE
# =========================

if st.session_state.page == "Home":

    st.write("")

    # Two-column hero section
    left, right = st.columns(
        [1, 1.1],
        gap="large"
    )

    with left:

        st.markdown(
            '<div class="hero-badge">🏥 DHQ Hospital Attock</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-title">'
            'Hospital <span>Rush-Hour</span><br>Analysis and Prediction'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="pulse-wrap">'
            '<svg viewBox="0 0 480 60" width="100%" height="60" '
            'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            '<polyline class="pulse-line" points="0,32 120,32 150,32 168,8 '
            '190,54 212,20 228,32 330,32 360,32 378,8 400,54 422,20 438,32 480,32"/>'
            '</svg>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-subtitle">'
            'Explore patient-load patterns and predict '
            'expected patient counts using <b>machine learning</b>.'
            '</div>',
            unsafe_allow_html=True
        )

        st.write("")
        st.write("")

        # Navigation buttons
        button1, button2 = st.columns(2, gap="small")

        with button1:
            if st.button(
                "Patient Analysis",
                use_container_width=True
            ):
                st.session_state.page = "Analysis"
                st.rerun()

        with button2:
            if st.button(
                "Patient Prediction",
                use_container_width=True
            ):
                st.session_state.page = "Prediction"
                st.rerun()

        st.write("")
        st.caption(
            "Academic project using synthetic dummy data, "
            "not actual hospital records."
        )

    with right:

        image_path = (
            project_dir / "assets" / "hospital.jpg"
        )

        if image_path.exists():

            st.image(
                str(image_path),
                use_container_width=True
            )

        else:
            st.warning(
                "Please add hospital.jpg inside the assets folder."
            )


# =========================
# ANALYSIS PAGE
# =========================

elif st.session_state.page == "Analysis":

    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()

    st.title("Patient Load Analysis")

    st.write(
        "Explore patient trends in the DHQ Hospital Attock dataset."
    )

    st.info(
        "The following analysis is based on synthetic demonstration data."
    )

    # Dataset overview
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))

    col2.metric(
        "Average Patients",
        round(df["Patient_Count"].mean(), 2)
    )

    col3.metric(
        "Maximum Patients",
        int(df["Patient_Count"].max())
    )

    st.divider()

    # Hourly analysis
    st.subheader("Average Patients Per Hour")

    hourly_data = df.groupby("Hour")["Patient_Count"].mean()

    st.bar_chart(hourly_data, color="#1F4D3A")

    busiest_hour = hourly_data.idxmax()

    st.markdown(
        f'<div class="insight"><span class="icon">⏰</span>'
        f'<span>Busiest Hour: <b>{busiest_hour}:00</b> '
        f'({hourly_data.max():.2f} average patients)</span></div>',
        unsafe_allow_html=True
    )

    # Daily analysis
    st.subheader("Average Patients Per Day")

    days_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    daily_data = (
        df.groupby("Day")["Patient_Count"]
        .mean()
        .reindex(days_order)
    )

    st.bar_chart(daily_data, color="#E4572E")

    busiest_day = daily_data.idxmax()

    st.markdown(
        f'<div class="insight"><span class="icon">📅</span>'
        f'<span>Busiest Day: <b>{busiest_day}</b> '
        f'({daily_data.max():.2f} average patients)</span></div>',
        unsafe_allow_html=True
    )

    # Time period analysis
    st.subheader("Patient Load by Time Period")

    period_data = (
        df.groupby("Time_Period")["Patient_Count"]
        .mean()
    )

    st.bar_chart(period_data, color="#2F6B50")

    # Weekend analysis
    st.subheader("Weekday vs Weekend")

    weekend_data = (
        df.groupby("Is_Weekend")["Patient_Count"]
        .mean()
    )

    weekend_data.index = ["Weekday", "Weekend"]

    st.bar_chart(weekend_data, color="#A3B18A")


# =========================
# PREDICTION PAGE
# =========================

elif st.session_state.page == "Prediction":

    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()

    st.title("Patient Count Prediction")

    st.write(
        "Enter the required details to estimate the expected "
        "patient count."
    )

    st.info(
        "Prediction is based on the trained Random Forest model "
        "and synthetic dataset."
    )

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            hour = st.selectbox(
                "Select Hour",
                [8, 9, 10, 11, 12, 13, 14]
            )

            day = st.selectbox(
                "Select Day",
                [
                    "Monday", "Tuesday", "Wednesday",
                    "Thursday", "Friday", "Saturday", "Sunday"
                ]
            )

        with col2:

            doctors = st.selectbox(
                "Available Doctors",
                [2, 3, 4, 5]
            )

            month = st.selectbox(
                "Select Month",
                list(range(1, 13))
            )

        predict_button = st.form_submit_button(
            "Predict Patient Count",
            use_container_width=True
        )

    if predict_button:

        is_weekend = (
            1 if day in ["Saturday", "Sunday"] else 0
        )

        input_data = {
            "Hour": hour,
            "Is_Weekend": is_weekend,
            "Doctors_Available": doctors,
            "Month": month
        }

        # Add one-hot encoded day columns
        for column in features.columns:

            if column.startswith("Day_"):

                input_data[column] = (
                    1 if column == "Day_" + day else 0
                )

        # Match training feature order
        input_df = pd.DataFrame(
            [input_data],
            columns=features.columns
        )

        prediction = model.predict(input_df)[0]

        prediction = max(0, round(prediction))

        st.markdown(
            f'<div class="result-card">'
            f'<div class="result-label">Estimated Patient Count</div>'
            f'<div class="result-number">{prediction}</div>'
            f'<div class="result-unit">patients</div>'
            f'</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "This is an estimate from synthetic training data, "
            "not a real hospital forecast."
        )