import sys
import os
import json
import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

STATE_FILE = os.path.join(os.path.dirname(__file__), "../demo/state.json")

st.set_page_config(layout="wide")

# Auto refresh every 3 seconds
st_autorefresh(interval=3000, key="demo_refresh")

st.title("LLM-SRE Autonomous Incident System")

# ---------- helpers ----------
def read_state():
    with open(STATE_FILE) as f:
        return json.load(f)

def write_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

state = read_state()

# ---------- tabs ----------
tab1, tab2, tab3 = st.tabs(
    ["System Dashboard", "Incident Timeline", "Architecture"]
)

# ============================================================
# TAB 1 — DASHBOARD
# ============================================================

with tab1:

    if st.button("Trigger Incident"):
        state["trigger_failure"] = True
        write_state(state)
        st.toast("Failure injected")

    status = state["status"]

    if status == "HEALTHY":
        st.success("System Healthy")

    elif status == "INCIDENT":
        st.error("Incident Detected")

    elif status == "RECOVERING":
        st.warning("System Recovering")

    if state["metrics"]:
        latest = state["metrics"][-1]

        c1, c2, c3 = st.columns(3)

        c1.metric("Latency (ms)", latest["latency_ms"])
        c2.metric("Error Rate", latest["error_rate"])
        c3.metric("CPU %", latest["cpu"])

    st.subheader("Metrics Trend")

    df = pd.DataFrame(state["metrics"])

    if not df.empty:
        st.line_chart(
            df.set_index("timestamp")[["latency_ms", "error_rate"]]
        )

    # ------------------------------
    # LLM Diagnosis Panel
    # ------------------------------

    st.subheader("LLM Root Cause Analysis")

    diagnosis = state.get("diagnosis")

    if diagnosis:

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Root Cause")
            st.write(diagnosis.get("root_cause", "N/A"))

            st.markdown("### Immediate Fix")
            st.write(diagnosis.get("immediate_fix", "N/A"))

        with col2:
            st.markdown("### Long Term Fix")
            st.write(diagnosis.get("long_term_fix", "N/A"))

            st.markdown("### Confidence")

            conf = diagnosis.get("confidence", 0)

            if isinstance(conf, float):
                st.progress(conf)
            else:
                st.progress(0)

    else:
        st.info("No diagnosis yet.")

# ============================================================
# TAB 2 — INCIDENT TIMELINE
# ============================================================

with tab2:

    st.subheader("Incident Timeline")

    if state["incidents"]:
        timeline = pd.DataFrame(state["incidents"])
        st.dataframe(timeline, use_container_width=True)
    else:
        st.info("No incidents detected yet.")

# ============================================================
# TAB 3 — ARCHITECTURE VIEW
# ============================================================

with tab3:

    st.subheader("System Architecture")

    st.markdown(
        """Telemetry Producer -> Incident Detection -> LLM Diagnosis (Azure OpenAI via Foundry) -> Automated Remediation -> System Recovery """
    )

    st.markdown(
        """
### Technologies Used

- **Streamlit** — Real-time UI
- **Azure OpenAI (Azure AI Foundry)** — Root cause analysis
- **Python services** — incident detection & remediation
- **Telemetry simulator** — metrics + logs generation

This demo simulates how production systems can automatically detect failures,
analyze root cause using LLMs, and apply remediation to reduce downtime.
"""
    )

st.caption("Auto refresh every 3 seconds")