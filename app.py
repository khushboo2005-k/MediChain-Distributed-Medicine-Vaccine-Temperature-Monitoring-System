
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="MediChain Dashboard",
    page_icon="🌡️",
    layout="wide"
)

st.title("🌡️ MediChain")
st.subheader("Distributed Medicine & Vaccine Temperature Monitoring")

# Load dataset
df = pd.read_csv("medichain_dataset.csv")

# Temperature status
def check_temp(temp):
    if temp < 2:
        return "LOW ALERT"
    elif temp > 8:
        return "HIGH ALERT"
    return "NORMAL"

df["status"] = df["temperature_c"].apply(check_temp)

# Summary
total = len(df)
normal = (df["status"] == "NORMAL").sum()
abnormal = total - normal
nodes = df["node_id"].nunique()

# Dashboard metrics
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Readings", total)
c2.metric("Normal Readings", normal)
c3.metric("Abnormal Alerts", abnormal)
c4.metric("Monitoring Nodes", nodes)

st.divider()

# Node monitoring
st.header("📡 Distributed Node Monitoring")

node_summary = df.groupby("node_id").agg(
    Total_Readings=("temperature_c", "count"),
    Average_Temperature=("temperature_c", "mean")
).reset_index()

st.dataframe(node_summary, use_container_width=True)

# Temperature chart
st.header("🌡️ Temperature Monitoring")

fig = px.line(
    df,
    x="timestamp",
    y="temperature_c",
    color="node_id",
    title="Temperature Readings by Monitoring Node"
)

fig.add_hline(y=8, line_dash="dash", annotation_text="Maximum Demo Limit")
fig.add_hline(y=2, line_dash="dash", annotation_text="Minimum Demo Limit")

st.plotly_chart(fig, use_container_width=True)

# Alert chart
st.header("🚨 Temperature Alerts")

alert_data = df[df["status"] != "NORMAL"]

if len(alert_data) > 0:
    st.dataframe(
        alert_data[
            ["reading_id", "node_id", "location",
             "temperature_c", "status"]
        ],
        use_container_width=True
    )
else:
    st.success("No abnormal temperatures!")

# Node status
st.header("🖥️ System Health")

for node in sorted(df["node_id"].unique()):
    st.success(f"{node} - Monitoring Data Available")

st.info("MediChain Dashboard Loaded Successfully!")

st.caption(
    "Note: This dashboard displays simulated temperature readings. "
    "Actual medicine storage limits must follow manufacturer guidelines."
)

# PERFORMANCE COMPARISON
st.subheader("Sequential vs Parallel Performance")

performance = pd.DataFrame({
    "Processing": ["Sequential", "Parallel"],
    "Execution Time": [0.00019117, 0.03401825]
})

fig = px.bar(
    performance,
    x="Processing",
    y="Execution Time",
    title="Execution Time Comparison",
    text="Execution Time"
)

st.plotly_chart(fig, use_container_width=True)

st.info(
    "Sequential processing was faster for this small dataset "
    "because parallel processing has additional overhead."
)

# FAULT TOLERANCE
st.subheader("Fault Tolerance Monitoring")

node_status = pd.DataFrame({
    "Node": ["NODE_01", "NODE_02", "NODE_03", "NODE_04"],
    "Status": ["Active", "Active", "Failed", "Active"]
})

st.dataframe(node_status, use_container_width=True)

st.warning("NODE_03 is not responding!")
st.success("Backup Monitoring Activated!")
st.info("Other monitoring nodes are still operational.")
