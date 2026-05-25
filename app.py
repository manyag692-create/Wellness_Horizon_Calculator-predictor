# =========================================================
# 🔥 ULTIMATE 3D FITNESS AI DASHBOARD
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import time
from streamlit_option_menu import option_menu

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🏋️ Wellness Horizon AI",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(
        135deg,
        #0f0c29,
        #302b63,
        #24243e
    );
    background-size: 400% 400%;
    animation: gradient 15s ease infinite;
    color: white;
}

@keyframes gradient {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* ===================================================== */
/* MAIN TITLE */
/* ===================================================== */

.main-title {
    font-size: 72px;
    font-weight: 800;
    text-align: center;
    letter-spacing: 3px;
    background: linear-gradient(
        90deg,
        #ff6ec4,
        #7873f5,
        #4ADEDE,
        #C86DD7
    );
    background-size: 300% 300%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shine 6s ease infinite;
    text-shadow: 0px 0px 40px rgba(255,255,255,0.3);
    margin-top: 10px;
}

@keyframes shine {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* ===================================================== */
/* METRIC CARD */
/* ===================================================== */

.metric-card {
    background: linear-gradient(145deg,#1e1e2f,#2d2d44);
    border-radius: 20px;
    padding: 20px;
    text-align: center;
    color: white;
    box-shadow: 0 10px 25px rgba(0,0,0,0.4);
}

.metric-card h2 {
    color: #00f5ff;
}

.metric-card h1 {
    color: #ffcc00;
}

/* ===================================================== */
/* BUTTON */
/* ===================================================== */

.stButton>button {
    background: linear-gradient(to right,#ff512f,#dd2476);
    color: white;
    border-radius: 15px;
    border: none;
    padding: 12px 25px;
    font-size: 18px;
    font-weight: bold;
}

.stButton>button:hover {
    transform: scale(1.05);
}

/* ===================================================== */
/* SIDEBAR */
/* ===================================================== */

section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.45);
}

/* ===================================================== */
/* LABELS */
/* ===================================================== */

label {
    color: white !important;
    font-size: 18px !important;
    font-weight: 600 !important;
}

.stSlider span {
    color: #ffcc00 !important;
}

/* ===================================================== */
/* AI INSIGHTS NUMBERS */
/* ===================================================== */

[data-testid="stMetricValue"] {
    color: #00ffcc !important;
    font-size: 40px !important;
    font-weight: bold !important;
}

/* ===================================================== */
/* GRAPH TITLES */
/* ===================================================== */

.js-plotly-plot .plotly .gtitle {
    fill: #00f5ff !important;
    font-size: 28px !important;
    font-weight: bold !important;
}

/* GRAPH TEXT */

.js-plotly-plot text {
    fill: white !important;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# LOAD DATA
# =========================================================

df = pd.read_csv("gym_members_exercise_tracking.csv")

df.columns = df.columns.str.strip()

# =========================================================
# LOAD MODEL
# =========================================================

model = joblib.load("linear_model.pkl")

# =========================================================
# REQUIRED MODEL FEATURES
# =========================================================

feature_columns = [
    'Age',
    'Weight (kg)',
    'Height (m)',
    'Max_BPM',
    'Avg_BPM',
    'Resting_BPM',
    'Session_Duration (hours)',
    'Calories_Burned',
    'Fat_Percentage',
    'Water_Intake (liters)',
    'Workout_Frequency (days/week)',
    'Experience_Level',
    'BMI',
    'Gender_Male',
    'Workout_Type_HIIT',
    'Workout_Type_Strength',
    'Workout_Type_Yoga'
]

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <h1 style='text-align:center;color:white;'>
    🌌 WELLNESS HORIZON
    </h1>
    """, unsafe_allow_html=True)

    selected = option_menu(
        menu_title=None,
        options=[
            "Dashboard",
            "Predict Calories",
            "3D Analytics",
            "AI Insights"
        ],
        icons=[
            "house",
            "activity",
            "bar-chart",
            "robot"
        ],
        default_index=0
    )

# =========================================================
# DASHBOARD
# =========================================================

if selected == "Dashboard":

    st.markdown("""
    <div class='main-title'>
    ✨ WELLNESS HORIZON ✨
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class='metric-card'>
        <h2>👥 Users</h2>
        <h1>{len(df)}</h1>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class='metric-card'>
        <h2>🔥 Avg Calories</h2>
        <h1>{int(df['Calories_Burned'].mean())}</h1>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class='metric-card'>
        <h2>⏱ Avg Workout</h2>
        <h1>{int(df['Session_Duration (hours)'].mean()*60)}m</h1>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class='metric-card'>
        <h2>💪 Experience</h2>
        <h1>{df['Experience_Level'].max()}</h1>
        </div>
        """, unsafe_allow_html=True)

    fig = px.scatter_3d(
        df,
        x='Age',
        y='Weight (kg)',
        z='Calories_Burned',
        color='Calories_Burned',
        size='Session_Duration (hours)',
        hover_data=['Gender'],
        title='🔥 3D Fitness Visualization'
    )

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        height=700,
        title_font=dict(
            size=28,
            color="#00f5ff"
        )
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# PREDICTION
# =========================================================

elif selected == "Predict Calories":

    st.markdown("""
    <div class='main-title'>
    ⚡ AI CALORIE PREDICTOR
    </div>
    """, unsafe_allow_html=True)

    col1,col2 = st.columns(2)

    with col1:

        age = st.slider("🎂 Age", 15, 80, 25)
        weight = st.slider("⚖ Weight (kg)", 40, 150, 70)
        height = st.slider("📏 Height (m)", 1.3, 2.3, 1.70)
        max_bpm = st.slider("🔥 Max BPM", 100, 220, 180)
        avg_bpm = st.slider("❤️ Avg BPM", 60, 200, 120)
        resting_bpm = st.slider("💓 Resting BPM", 40, 100, 70)

    with col2:

        duration = st.slider("⏱ Workout Duration", 0.5, 5.0, 1.0)
        fat = st.slider("🔥 Fat %", 5.0, 40.0, 18.0)
        water = st.slider("💧 Water Intake", 1.0, 10.0, 3.0)
        workout_freq = st.slider("📅 Workout Frequency", 1, 7, 3)
        experience = st.selectbox("🏋 Experience", [1,2,3])
        gender = st.selectbox("🧑 Gender", ["Male","Female"])

        workout_type = st.selectbox(
            "🏃 Workout Type",
            ["Cardio","HIIT","Strength","Yoga"]
        )

    bmi = weight / (height ** 2)

    input_df = pd.DataFrame(
        np.zeros((1, len(feature_columns))),
        columns=feature_columns
    )

    input_df['Age'] = age
    input_df['Weight (kg)'] = weight
    input_df['Height (m)'] = height
    input_df['Max_BPM'] = max_bpm
    input_df['Avg_BPM'] = avg_bpm
    input_df['Resting_BPM'] = resting_bpm
    input_df['Session_Duration (hours)'] = duration
    input_df['Calories_Burned'] = 0
    input_df['Fat_Percentage'] = fat
    input_df['Water_Intake (liters)'] = water
    input_df['Workout_Frequency (days/week)'] = workout_freq
    input_df['Experience_Level'] = experience
    input_df['BMI'] = bmi

    input_df['Gender_Male'] = 1 if gender == "Male" else 0

    if workout_type == "HIIT":
        input_df['Workout_Type_HIIT'] = 1

    elif workout_type == "Strength":
        input_df['Workout_Type_Strength'] = 1

    elif workout_type == "Yoga":
        input_df['Workout_Type_Yoga'] = 1

    if st.button("🚀 Predict Calories Burned"):

        with st.spinner("AI analyzing your workout..."):

            progress = st.progress(0)

            for i in range(100):
                time.sleep(0.01)
                progress.progress(i + 1)

        prediction = model.predict(input_df)[0]

        st.success(
            f"🔥 Estimated Calories Burned: {prediction:.2f}"
        )

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=prediction,
            title={'text': "Calories Burned"},
            gauge={
                'axis': {'range': [None, 1500]},
                'bar': {'color': "orange"},
                'steps': [
                    {'range': [0, 500], 'color': "#1f77b4"},
                    {'range': [500, 1000], 'color': "#ff7f0e"},
                    {'range': [1000, 1500], 'color': "#d62728"}
                ]
            }
        ))

        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            height=500,
            title_font=dict(
                size=28,
                color="#00f5ff"
            )
        )

        st.plotly_chart(fig, use_container_width=True)

# =========================================================
# ANALYTICS
# =========================================================

elif selected == "3D Analytics":

    st.markdown("""
    <div class='main-title'>
    📊 3D FITNESS ANALYTICS
    </div>
    """, unsafe_allow_html=True)

    col1,col2 = st.columns(2)

    with col1:

        fig = px.scatter(
            df,
            x='BMI',
            y='Calories_Burned',
            color='Experience_Level',
            size='Weight (kg)',
            animation_frame='Experience_Level',
            title='🔥 Animated BMI Analysis'
        )

        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font=dict(
                size=28,
                color="#00f5ff"
            )
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig2 = px.density_heatmap(
            df,
            x='Age',
            y='Calories_Burned',
            z='Workout_Frequency (days/week)',
            title='⚡ Heatmap Performance'
        )

        fig2.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font=dict(
                size=28,
                color="#00f5ff"
            )
        )

        st.plotly_chart(fig2, use_container_width=True)

# =========================================================
# AI INSIGHTS
# =========================================================

elif selected == "AI Insights":

    st.markdown("""
    <div class='main-title'>
    🤖 AI FITNESS INSIGHTS
    </div>
    """, unsafe_allow_html=True)

    st.metric(
        "🔥 Average Calories Burned",
        f"{df['Calories_Burned'].mean():.2f}"
    )

    st.metric(
        "⚡ Maximum Calories Burned",
        f"{df['Calories_Burned'].max():.2f}"
    )

    st.metric(
        "📊 Average BMI",
        f"{df['BMI'].mean():.2f}"
    )

    st.balloons()

# =========================================================
# FOOTER
# =========================================================

st.write("")
st.write("")

st.markdown("""
<div style='text-align:center;color:white;padding:20px;'>
⚡ Built with Streamlit + Plotly + AI <br>
🚀 Designed for Next Level User Experience
</div>
""", unsafe_allow_html=True)