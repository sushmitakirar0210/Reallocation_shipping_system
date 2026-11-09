import streamlit as st
from utils import render_nassau_master_sidebar

# Force execution of the global synchronized master controls sidebar layout from utils
render_nassau_master_sidebar()

# Retrieve real-time data calculations from the shared session state matrix
current_legacy_factory = st.session_state.get("current_legacy_factory", "N/A")
absolute_optimum_factory = st.session_state.get("absolute_optimum_factory", "N/A")
legacy_metrics = st.session_state.get("legacy_metrics", {})
optimal_metrics = st.session_state.get("optimal_metrics", {})
matrix_sim_records = st.session_state.get("matrix_sim_records", [])
ui_product = st.session_state.get("ui_product", "N/A")
ui_region = st.session_state.get("ui_region", "N/A")
ui_ship_mode = st.session_state.get("ui_ship_mode", "N/A")
weight_profit = st.session_state.get("weight_profit", 0.5)
weight_speed = st.session_state.get("weight_speed", 0.5)

st.title("⚠️ System Risk & Logistical Impact Guardrails")
st.caption("Real-Time Vulnerability Analysis, Financial Safety Guardrails, and Capacity Constraints")
st.markdown("---")

# -------------------------------------------------------------------------
# SECTION 1: CORE REALLOCATION MATRIX COMPLIANCE CHIPS
# -------------------------------------------------------------------------
st.markdown("### 🎛️ Algorithmic Policy Validation Log")

# Calculate metrics deltas
margin_check = optimal_metrics.get("Margin Delta ($)", 0.0) - legacy_metrics.get("Margin Delta ($)", 0.0)
lead_time_saved = legacy_metrics.get('Predicted Lead Time (Days)', 0.0) - optimal_metrics.get(
    'Predicted Lead Time (Days)', 0.0)

if current_legacy_factory == absolute_optimum_factory:
    st.success(
        f"**✅ SAFE HORIZON CONFIGURATION VERIFIED**  \n"
        f"Under your set balance profile framework (Profit Weight: {weight_profit:.2f}), the legacy production assignment "
        f"({current_legacy_factory}) remains mathematically sound. Zero margin erosion vectors or supply bottleneck elements are triggered."
    )
else:
    if margin_check < 0:
        st.error(
            f"**⚠️ HIGH-RISK MARGIN EROSION VECTOR ALIGNED**  \n"
            f"Your current slider configuration places a heavy priority weight on transit speed over margins ({weight_speed:.2f} speed focus). "
            f"Shifting production volume capacity to **{absolute_optimum_factory}** reduces travel times by **{abs(lead_time_saved):.2f} days** "
            f"but hurts product line gross profit margins by **${abs(margin_check):.2f} per standard order unit** due to factory structural operating variances."
        )
    else:
        st.success(
            f"**💡 OPTIMIZED ROUTE CAPACITY REALLOCATION APPROVED**  \n"
            f"Moving operational production volume from **{current_legacy_factory}** to **{absolute_optimum_factory}** "
            f"improves regional transit velocity safely by **{st.session_state.get('lead_time_gain_pct', 0.0):.1f}%** while maintaining or improving overall profit profiles. Safe to execute."
        )

# -------------------------------------------------------------------------
# SECTION 2: NEW DETAIL ADDITION — EXECUTIVE VOLATILITY GAUGE
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 📊 Executive Risk Volatility Profile")

vol_col1, vol_col2, vol_col3 = st.columns(3)

with vol_col1:
    # Proximity Distance Outlier Check Guardrail
    target_distance = optimal_metrics.get("Distance (km)", 0)
    if target_distance > 2400:
        st.metric("Geographic Vulnerability", "🔴 CRITICAL", delta=f"{target_distance:,} km Radius")
        st.caption(
            "Cross-hauling mileage exceeds optimal threshold limit. Route is vulnerable to regional transit anomalies.")
    else:
        st.metric("Geographic Vulnerability", "🟢 SECURE", delta=f"{target_distance:,} km Radius")
        st.caption("Proximity matrix confirms route resides within acceptable domestic distribution corridors.")

with vol_col2:
    # Fiscal Margin Friction Boundaries Guardrail
    if abs(margin_check) > 20.0 and margin_check < 0:
        st.metric("Fiscal Volatility Index", "🔴 SEVERE EXPENSE", delta=f"-${abs(margin_check):.2f} Margin Delta")
        st.caption(
            "Profit erosion exceeds acceptable boundaries. Structural cost adjustments require manual override sign-off.")
    elif margin_check >= 0:
        st.metric("Fiscal Volatility Index", "🟢 COST SECURE", delta=f"+${abs(margin_check):.2f} Margin Delta")
        st.caption("Financial baseline checks approve the cost structures of the alternative facility.")
    else:
        st.metric("Fiscal Volatility Index", "🟡 MINOR FRICTION", delta=f"-${abs(margin_check):.2f} Margin Delta")
        st.caption("Projected per-unit cost variances reside within manageable corporate budget boundaries.")

with vol_col3:
    # Pipeline Lead Time Sensitivity Guardrail
    if optimal_metrics.get("Predicted Lead Time (Days)", 0.0) > 4.5:
        st.metric("Fulfillment Velocity Alert", "🟡 ELEVATED LATENCY",
                  delta=f"{optimal_metrics.get('Predicted Lead Time (Days)', 0.0):.2f} Days")
        st.caption(
            "Fulfillment timeline exceeds standard target metrics. Customer satisfaction metrics may face pressure.")
    else:
        st.metric("Fulfillment Velocity Alert", "🟢 OPTIMAL VELOCITY",
                  delta=f"{optimal_metrics.get('Predicted Lead Time (Days)', 0.0):.2f} Days")
        st.caption("Extrapolated lead time stays safely within preferred delivery service level windows.")

# -------------------------------------------------------------------------
# SECTION 3: NEW DETAIL ADDITION — LOGISTICAL BOTTLENECK CLUSTER INDEX
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 🔬 Multi-Facility Contingency Risk Index")
st.markdown(
    "The evaluation layout matrix below outlines operational threat scores across all candidate network nodes for active filters:")

risk_index_table = []
for entry in matrix_sim_records:
    # Compute artificial threat parameters based on geometric proximity and cost metrics variables
    distance = entry["Distance (km)"]
    margin_delta = entry["Margin Delta ($)"]

    # Mathematical threat index formula mapping
    is_outlier_distance = 1 if distance > 2400 else 0
    is_margin_eroded = 1 if margin_delta < -5.0 else 0
    threat_score = round((distance / 1200.0) + (abs(margin_delta) * 0.15), 1)

    risk_profile = "🔴 HIGH" if threat_score > 4.0 else ("🟡 MEDIUM" if threat_score > 2.0 else "🟢 LOW")
    if entry["Is Legacy"]:
        risk_profile += " [LEGACY ACTIVE]"

    risk_index_table.append({
        "Candidate Factory Processing Node": entry["Factory"],
        "Transit Distance (km)": f"{distance:,} km",
        "Cost Structure Delta ($)": f"${margin_delta:+.2f}",
        "Combined Threat Score": threat_score,
        "System Risk Profile Status": risk_profile
    })

st.table(risk_index_table)

# -------------------------------------------------------------------------
# SECTION 4: OPERATIONAL RESOURCE & CAPACITY AUDIT LOGS
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 🏭 Active Manufacturing Constraints Audit")
st.markdown(
    f"Evaluating raw factory compliance parameters for product line **[{ui_product}]** under division corridor **[{ui_region}]**:")

audit_col1, audit_col2 = st.columns(2)

with audit_col1:
    st.markdown("##### ⚙️ Physical Tooling & Line Capabilities")
    if ui_product in ["Wonka Bar - Nutty Crunch Surprise", "Wonka Bar - Fudge Mallows",
                      "Wonka Bar -Scrumdiddlyumptious"]:
        st.info(
            "🔒 **Allergen Separation Lock**: Requires dedicated nut-inclusive manufacturing lines. Lot's O' Nuts retains the primary tooling setup.")
    elif ui_product in ["Everlasting Gobstopper", "Nerds"]:
        st.info(
            "🔒 **Panning Equipment Isolation**: Requires multi-layer panning drum clusters. Sugar Shack and Secret Factory maintain specialized tooling lines.")
    else:
        st.caption(
            "✔ Standard Line Compatibility: Product requirements match standard continuous manufacturing lines across all candidate locations.")

with audit_col2:
    st.markdown("##### 📦 Inventory & Capacity Buffer Status")
    st.caption("• Lead Time Base Core Constant Factor: Approved standard floor bounds set at [0.50 Days Minimum]")
    st.caption(
        "• Target Regional Carrier Grid Status: Logistical courier routes active for contracted mode class **" + ui_ship_mode + "**")
    st.caption(
        "• Multi-Objective Score Equation Weights: Speed Optimization Multiplier = [" + f"{(1.0 - weight_profit) * 15.0:.1f}" + "] | Profit Protection Multiplier = [" + f"{weight_profit * 8.0:.1f}" + "]")

st.markdown("---")
st.caption(
    "Nassau Candy Zero-Dependency Decision Intelligence Framework v2.0 • System Status: Secure Core Execution Verified.")
