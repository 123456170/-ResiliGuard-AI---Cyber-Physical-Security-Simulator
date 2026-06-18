import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="ResiliGuard AI", layout="wide")

st.title("🛡️ ResiliGuard AI - Cyber-Physical Security Simulator")
st.markdown("""
A lightweight resilience simulation engine for cyber-physical systems.  
Upload logs, define threats, and generate resilience scores + defense strategies.
""")

# -----------------------------
# Input Section
# -----------------------------
st.sidebar.header("⚙️ System Inputs")

system_name = st.sidebar.text_input("System Name", "Industrial IoT Network")

threat_level = st.sidebar.selectbox(
    "Threat Intelligence Level",
    ["Low", "Medium", "High", "Critical"]
)

attack_surface = st.sidebar.multiselect(
    "Attack Surface",
    ["Network", "IoT Devices", "Cloud APIs", "Human Access", "SCADA Systems"],
    default=["Network", "IoT Devices"]
)

monitoring_maturity = st.sidebar.slider("Monitoring Maturity", 0, 100, 50)
zero_trust_level = st.sidebar.slider("Zero Trust Implementation", 0, 100, 40)
incident_response = st.sidebar.slider("Incident Response Readiness", 0, 100, 60)

# -----------------------------
# Risk Engine
# -----------------------------
threat_weights = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Critical": 4
}

surface_risk = len(attack_surface) * 10
threat_risk = threat_weights[threat_level] * 15

base_risk = surface_risk + threat_risk
protection_score = (monitoring_maturity + zero_trust_level + incident_response) / 3

resilience_score = max(0, 100 - base_risk + (protection_score / 2))

# -----------------------------
# Output Dashboard
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("🔥 Base Risk", f"{base_risk}")
col2.metric("🛡️ Protection Score", f"{protection_score:.1f}")
col3.metric("📊 Resilience Score", f"{resilience_score:.1f}/100")

st.progress(int(resilience_score))

# -----------------------------
# Simulation Engine
# -----------------------------
st.subheader("⚔️ Attack Simulation")

attacks = [
    "Ransomware Lateral Movement",
    "IoT Device Compromise",
    "API Abuse / Injection",
    "Insider Credential Misuse",
    "SCADA Signal Manipulation"
]

np.random.shuffle(attacks)

simulation = []
for attack in attacks[:3]:
    impact = np.random.randint(30, 95)
    detection = np.random.randint(20, 90)
    recovery = np.random.randint(10, 85)

    survival = max(0, 100 - (impact - (detection + recovery) / 2))

    simulation.append([attack, impact, detection, recovery, survival])

df = pd.DataFrame(simulation, columns=[
    "Attack Type", "Impact", "Detection Capability", "Recovery Speed", "System Survival Score"
])

st.dataframe(df, use_container_width=True)

# -----------------------------
# Defense Recommendations
# -----------------------------
st.subheader("🧠 ResiliGuard Defense Recommendations")

recommendations = []

if zero_trust_level < 60:
    recommendations.append("Implement strict Zero Trust segmentation with continuous identity verification.")

if monitoring_maturity < 60:
    recommendations.append("Deploy real-time SIEM + anomaly detection across all cyber-physical nodes.")

if incident_response < 60:
    recommendations.append("Create automated incident response playbooks with rollback capability.")

if threat_level in ["High", "Critical"]:
    recommendations.append("Introduce network micro-segmentation and isolate OT/IT environments.")

recommendations += [
    "Enable device-level attestation for IoT hardware.",
    "Encrypt all inter-device communication (TLS 1.3 / mTLS).",
    "Implement continuous vulnerability scanning with automated patching pipelines."
]

for r in recommendations:
    st.write("•", r)

# -----------------------------
# Recovery Playbook
# -----------------------------
st.subheader("🔁 Recovery Playbook")

st.code(f"""
1. Detect anomaly via monitoring layer
2. Isolate affected segment (Network / IoT / SCADA)
3. Trigger rollback snapshot or last safe state
4. Revoke compromised credentials
5. Restore services in phased manner
6. Run post-incident forensic analysis
7. Update threat intelligence model
""")

st.success("ResiliGuard AI simulation complete.")