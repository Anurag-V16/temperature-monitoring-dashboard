import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime

st.set_page_config(page_title="Smart Temperature Dashboard", layout="wide")

# ------------------ STYLING ------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    color: white;
}
h1 {
    text-align: center;
    color: #00F5A0;
    font-size: 40px;
}
.metric-container {
    background-color: rgba(255,255,255,0.1);
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)
# ---------------------------------------------

st.title("🌡 Smart Temperature Monitoring Dashboard")

# Sidebar Controls
st.sidebar.header("⚙ Control Panel")
update_interval = st.sidebar.slider("Update Interval (seconds)", 1, 5, 2)
temp_min = st.sidebar.slider("Minimum Temperature", 10, 30, 20)
temp_max = st.sidebar.slider("Maximum Temperature", 30, 50, 35)

# Initialize session state
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Time", "Temperature"])

# Create placeholder for dynamic content
placeholder = st.empty()

# Generate new temperature
new_temp = random.uniform(temp_min, temp_max)

new_row = pd.DataFrame({
    "Time": [datetime.now()],
    "Temperature": [new_temp]
})

st.session_state.data = pd.concat(
    [st.session_state.data, new_row], ignore_index=True
)

with placeholder.container():

    # Metrics
    latest_temp = st.session_state.data["Temperature"].iloc[-1]
    avg_temp = st.session_state.data["Temperature"].mean()
    max_temp = st.session_state.data["Temperature"].max()

    col1, col2, col3 = st.columns(3)

    col1.metric("🌡 Current Temp (°C)", f"{latest_temp:.2f}")
    col2.metric("📊 Average Temp (°C)", f"{avg_temp:.2f}")
    col3.metric("🔥 Max Temp (°C)", f"{max_temp:.2f}")

    if latest_temp > 40:
        st.error("⚠ High Temperature Alert!")

    # Beautiful Chart
    st.subheader("📈 Temperature Trend")
    chart_data = st.session_state.data.set_index("Time")
    st.line_chart(chart_data)

    # Download button (outside loop logic)
    st.download_button(
        label="📥 Download Data as CSV",
        data=st.session_state.data.to_csv(index=False),
        file_name="temperature_data.csv",
        mime="text/csv",
        key="download_csv_unique"
    )

# Controlled refresh
time.sleep(update_interval)
st.rerun()
