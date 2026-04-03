import streamlit as st

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Animal Agriculture Lock-In Tool", layout="wide")

# -----------------------------
# TITLE + CREDIT
# -----------------------------
st.title("🌍 Animal Agriculture Lock-In & Expansion Risk Tool (Policy Edition)")
st.caption("Developed by Anusha Narain | Ahimsa Fellowship (2025–26)")

st.markdown("""
A decision-support system to assess structural lock-in, expansion risk, and strategic intervention pathways in animal agriculture.

**This tool identifies where intervention is most urgent and what kind is most effective.**
""")

# -----------------------------
# INPUTS
# -----------------------------
st.sidebar.header("🔧 Select Parameters")

geography = st.sidebar.selectbox(
    "Geography",
    ["India", "USA", "EU", "Brazil", "Southeast Asia", "Africa"]
)

species = st.sidebar.selectbox(
    "Species",
    ["Poultry", "Dairy", "Aquaculture", "Ruminants"]
)

scenario = st.sidebar.selectbox(
    "Policy Scenario",
    ["Baseline", "Subsidy Reform", "Finance Restriction", "Regulatory Push", "Full Transition Package"]
)

# -----------------------------
# DATA
# -----------------------------
infrastructure_scores = {"USA":3,"EU":3,"Brazil":3,"India":2,"Southeast Asia":2,"Africa":1}
subsidy_scores = {"USA":3,"EU":3,"Brazil":2,"India":2,"Southeast Asia":1,"Africa":1}
finance_scores = {"USA":2,"EU":2,"Brazil":3,"India":3,"Southeast Asia":3,"Africa":3}
market_scores = {"USA":2,"EU":1,"Brazil":3,"India":3,"Southeast Asia":3,"Africa":2}
policy_scores = {"USA":2,"EU":1,"Brazil":3,"India":2,"Southeast Asia":3,"Africa":2}

infra_species_adjustment = {"Poultry":1,"Dairy":1,"Aquaculture":2,"Ruminants":1}
species_factor = {"Poultry":1.2,"Dairy":1.0,"Aquaculture":1.3,"Ruminants":1.1}

system_type_factor = {"USA":1.2,"EU":1.1,"Brazil":1.15,"India":0.9,"Southeast Asia":1.0,"Africa":0.8}
policy_push = {"USA":1,"EU":0,"Brazil":2,"India":2,"Southeast Asia":2,"Africa":1}

expansion_map = {
    ("India","Poultry"): "Growing", ("India","Dairy"): "Saturated",
    ("India","Aquaculture"): "Growing", ("India","Ruminants"): "Saturated",
    ("USA","Poultry"): "Saturated", ("USA","Dairy"): "Saturated",
    ("USA","Aquaculture"): "Growing", ("USA","Ruminants"): "Saturated",
    ("EU","Poultry"): "Growing", ("EU","Dairy"): "Saturated",
    ("EU","Aquaculture"): "Growing", ("EU","Ruminants"): "Saturated",
    ("Brazil","Poultry"): "Growing", ("Brazil","Dairy"): "Growing",
    ("Brazil","Aquaculture"): "Frontier", ("Brazil","Ruminants"): "Growing",
    ("Southeast Asia","Poultry"): "Growing", ("Southeast Asia","Dairy"): "Frontier",
    ("Southeast Asia","Aquaculture"): "Frontier", ("Southeast Asia","Ruminants"): "Growing",
    ("Africa","Poultry"): "Frontier", ("Africa","Dairy"): "Growing",
    ("Africa","Aquaculture"): "Frontier", ("Africa","Ruminants"): "Growing",
}

# -----------------------------
# COMPUTATION
# -----------------------------
infra = infrastructure_scores[geography] + infra_species_adjustment[species]
subsidy = subsidy_scores[geography]
finance = finance_scores[geography]
market = market_scores[geography]
policy = policy_scores[geography]

if geography in ["India","Africa","Southeast Asia"]:
    finance *= 1.2

# Scenario effects (kept simple but meaningful)
if scenario == "Subsidy Reform":
    subsidy *= 0.85
elif scenario == "Finance Restriction":
    finance *= 0.85
elif scenario == "Regulatory Push":
    policy *= 0.85
elif scenario == "Full Transition Package":
    subsidy *= 0.8
    finance *= 0.8
    policy *= 0.8
    market *= 0.9

# Lock-in score
lock_in_score = (
    infra*0.2 + subsidy*0.2 + finance*0.25 + market*0.15 + policy*0.2
) * species_factor[species]

lock_in_score = lock_in_score * system_type_factor[geography]
lock_in_score += policy_push[geography]

expansion = expansion_map[(geography, species)]

# -----------------------------
# CLASSIFICATION
# -----------------------------
if lock_in_score >= 8:
    difficulty = "Deeply Entrenched"
elif lock_in_score >= 4:
    difficulty = "Structurally Locked"
else:
    difficulty = "Emerging Lock-In"

# -----------------------------
# RISK + PRIORITY
# -----------------------------
risk_val = 3 if expansion=="Frontier" else 2 if expansion=="Growing" else 1
expansion_risk = ["Low","Moderate","High"][risk_val-1]

priority_score = round((lock_in_score + (risk_val*2)), 2)

if priority_score >= 10:
    priority_label = "Critical Intervention Zone"
elif priority_score >= 7:
    priority_label = "High Priority"
else:
    priority_label = "Moderate Priority"

# -----------------------------
# DRIVER
# -----------------------------
drivers = {"Infrastructure":infra,"Subsidy":subsidy,"Finance":finance,"Market":market,"Policy":policy}
main_driver = max(drivers, key=drivers.get)

# -----------------------------
# INTERVENTIONS
# -----------------------------
interventions = []

if finance >= 2:
    interventions.append("Restrict financial flows into livestock expansion")
if subsidy >= 2:
    interventions.append("Reform or redirect agricultural subsidies")
if policy >= 2:
    interventions.append("Strengthen regulatory pressure")
if market >= 3:
    interventions.append("Shift corporate sourcing and demand")

if len(interventions) < 2:
    interventions.append("Cross-sector transition strategy required")

# -----------------------------
# UI — EXPANDED RESULTS
# -----------------------------
st.header("🔒 Lock-In Profile")
st.metric("Lock-In Score", round(lock_in_score,2))

st.header("📈 Expansion Dynamics")
st.info(f"Expansion Type: {expansion} | Risk Level: {expansion_risk}")

st.header("⚙️ System Difficulty")
st.warning(difficulty)

st.header("🚨 Priority Level")
st.metric(priority_label, priority_score)

# -----------------------------
# EXPANDED INSIGHTS
# -----------------------------
st.header("🧠 Interpretation")

st.markdown(f"""
**System Overview:**  
This is a **{difficulty.lower()} system** with **{expansion.lower()} expansion dynamics**.

**What this means:**
- High lock-in → strong resistance to change  
- Expansion stage → determines urgency  
- Policy scenario → affects how much leverage is available  

**Primary Constraint:** {main_driver}  
→ This is the most influential factor shaping system behavior.

**Strategic Focus:**  
Interventions should prioritize **{main_driver.lower()}-driven change pathways**.

**Intervention Logic:**
- Lock-in reduces when structural drivers weaken  
- Expansion risk determines urgency  
- Policy scenarios simulate different intervention strengths  
""")

# -----------------------------
# INTERVENTIONS
# -----------------------------
st.header("🎯 Intervention Pathways")

for i in interventions:
    st.write(f"• {i}")

# -----------------------------
# RISK STATEMENT
# -----------------------------
st.header("🚨 Risk & Urgency")

st.markdown(f"""
**Risk Assessment:**  
- Expansion Risk: **{expansion_risk}**  
- System State: **{difficulty}**

**Urgency Statement:**  
The system is currently in a state where:

- If expansion continues → lock-in will intensify  
- If interventions are delayed → transition costs increase  

👉 **{ 'Immediate intervention is critical.' if expansion=='Growing' else 'Early intervention can still shape outcomes.' }**
""")

# -----------------------------
# REPORT (WITH CREDIT)
# -----------------------------
report = f"""
LOCK-IN REPORT

Developed by: Anusha Narain | Ahimsa Fellowship (2025–26)

Location: {geography}
Species: {species}

Lock-In Score: {round(lock_in_score,2)}
Difficulty: {difficulty}
Expansion: {expansion}

Priority: {priority_label}
Main Driver: {main_driver}

Risk: {expansion_risk}

Interventions:
{chr(10).join(interventions)}
"""

st.download_button("📄 Generate Report", report, file_name="lockin_report.txt")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption("© Anusha Narain | Ahimsa Fellowship (2025–26)")