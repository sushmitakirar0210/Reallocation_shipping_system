import streamlit as st
from utils import render_nassau_master_sidebar

# Force the execution of the global synchronized master controls sidebar layout from utils
render_nassau_master_sidebar()

# Retrieve real-time data calculations out of the shared session state matrix
current_legacy_factory = st.session_state.get("current_legacy_factory", "N/A")
absolute_optimum_factory = st.session_state.get("absolute_optimum_factory", "N/A")
legacy_metrics = st.session_state.get("legacy_metrics", {})
optimal_metrics = st.session_state.get("optimal_metrics", {})
matrix_sim_records = st.session_state.get("matrix_sim_records", [])
ui_product = st.session_state.get("ui_product", "N/A")
ui_region = st.session_state.get("ui_region", "N/A")
ui_ship_mode = st.session_state.get("ui_ship_mode", "N/A")
weight_profit = st.session_state.get("weight_profit", 0.50)
weight_speed = st.session_state.get("weight_speed", 0.50)

st.title("🔄 Advanced What-If Scenario Analysis Matrix")
st.caption("Side-by-Side Simulation Network Reallocations & Variable Stress-Testing")
st.markdown("---")

# -------------------------------------------------------------------------
# SECTION 1: SIDE-BY-SIDE SIDE CORE STRATEGY VIEWPORTS
# -------------------------------------------------------------------------
st.markdown("### 🏢 Core Structural Reallocation Blueprint")
st.markdown(
    "Comparing the legacy default routing configuration against the algorithm's multi-objective optimum choice:")

col_b1, col_b2 = st.columns(2)

with col_b1:
    st.markdown(
        "<div style='background-color: #fdf2f2; padding: 15px; border-radius: 5px; border-left: 5px solid #e74c3c;'><strong>CURRENT LEGACY NODE CONFIGURATION</strong></div>",
        unsafe_allow_html=True)
    st.error(f"🏭 **Assigned Facility**: {current_legacy_factory}")

    # Nested Metric Grid inside layout block
    sub_col_l1, sub_col_l2 = st.columns(2)
    with sub_col_l1:
        st.metric("Predicted Lead Time", f"{legacy_metrics.get('Predicted Lead Time (Days)', 0.0):.2f} Days")
    with sub_col_l2:
        st.metric("Geographic Radius Distance", f"{legacy_metrics.get('Distance (km)', 0.0):,} km")

    st.caption("🔒 Status: Default static routing infrastructure rule applied.")

with col_b2:
    st.markdown(
        "<div style='background-color: #f4faf6; padding: 15px; border-radius: 5px; border-left: 5px solid #2ecc71;'><strong>PROPOSED ALGORITHMIC REALLOCATION</strong></div>",
        unsafe_allow_html=True)
    st.success(f"🏭 **Suggested Facility**: {absolute_optimum_factory}")

    sub_col_r1, sub_col_r2 = st.columns(2)
    with sub_col_r1:
        time_delta = optimal_metrics.get('Predicted Lead Time (Days)', 0.0) - legacy_metrics.get(
            'Predicted Lead Time (Days)', 0.0)
        st.metric(
            "Optimized Lead Time",
            f"{optimal_metrics.get('Predicted Lead Time (Days)', 0.0):.2f} Days",
            delta=f"{time_delta:.2f} Days" if current_legacy_factory != absolute_optimum_factory else None,
            delta_color="inverse"
        )
    with sub_col_r2:
        dist_delta = optimal_metrics.get('Distance (km)', 0.0) - legacy_metrics.get('Distance (km)', 0.0)
        st.metric(
            "Optimized Distance Vector",
            f"{optimal_metrics.get('Distance (km)', 0.0):,} km",
            delta=f"{dist_delta:+,} km" if current_legacy_factory != absolute_optimum_factory else None,
            delta_color="inverse"
        )

    st.caption("⚙️ Status: Multi-objective optimization solution generated dynamically.")

# -------------------------------------------------------------------------
# SECTION 2: DYNAMIC ROUTE SCORECARD CHIPS (NEW DETAILS FIELD)
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 📈 Scenario Impact Scorecard")

# Compute performance variations
lead_time_saved = legacy_metrics.get('Predicted Lead Time (Days)', 0.0) - optimal_metrics.get(
    'Predicted Lead Time (Days)', 0.0)
margin_shift = optimal_metrics.get('Margin Delta ($)', 0.0) - legacy_metrics.get('Margin Delta ($)', 0.0)

score_col1, score_col2, score_col3 = st.columns(3)
with score_col1:
    st.info(
        f"⏱️ **Fulfillment Velocity Impact**:\n\nNet change of **{abs(lead_time_saved):.2f} Days** in regional delivery windows.")
with score_col2:
    if margin_shift < 0:
        st.warning(
            f"💸 **Financial Margin Vulnerability**:\n\nExecuting this switch causes a margin hit of **${abs(margin_shift):.2f}** per standard unit.")
    elif margin_shift > 0:
        st.success(
            f"💰 **Financial Margin Enhancement**:\n\nExecuting this switch unlocks an extra **${abs(margin_shift):.2f}** per standard unit profit.")
    else:
        st.caption(
            "ℹ️ **Financial Cost Friction**:\n\nNo cost delta variations detected across the matching production paths.")
with score_col3:
    efficiency_index = "Optimized" if current_legacy_factory != absolute_optimum_factory else "Maximum Baseline"
    st.metric("Network Reallocation Index", efficiency_index)

# -------------------------------------------------------------------------
# SECTION 3: WEIGHT PARAMETER SENSITIVITY RUNTIME TABLE
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### ⚖️ Slider Sensitivity Analysis Table")
st.markdown(
    "The grid matrix below stress-tests the utility engine by sweeping the slider weights from **0% Profit Focus to 100% Profit Focus** to show what the mathematical champion facility would be under alternative corporate priorities:")

sensitivity_matrix = []
# Loop from 0.0 to 1.0 at 10% steps
for step_p in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
    step_s = 1.0 - step_p
    best_fac_temp = current_legacy_factory
    best_score_temp = float("inf")

    for entry in matrix_sim_records:
        # Re-apply utility equation balancing function across simulated steps
        sim_score = (entry["Predicted Lead Time (Days)"] * step_s * 15.0) + (
                    abs(entry["Margin Delta ($)"]) * step_p * 8.0)
        if sim_score < best_score_temp:
            best_score_temp = sim_score
            best_fac_temp = entry["Factory"]

    sensitivity_matrix.append({
        "Financial Margin Weight": f"{step_p:.1f}",
        "Transit Velocity Focus (Speed)": f"{step_s:.1f}",
        "Calculated Optimal Facility Suggested": best_fac_temp,
        "System Target Alignment": "🎯 Active Selection Match" if abs(step_p - weight_profit) < 0.01 else ""
    })

st.table(sensitivity_matrix)

# -------------------------------------------------------------------------
# SECTION 4: NETWORK CONSTRAINTS LOGS
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### ⚙️ Multi-Variant Log Details Summary")
st.text(f"• Active Simulation Scope: SKU Pipeline Focus = [{ui_product}]")
st.text(f"• Spatial Inbound Corridor Constraints: Target Area Boundary = [{ui_region}] Zone")
st.text(f"• Logistical Base Matrix Configuration: Freight Priority Tier = [{ui_ship_mode}]")
st.text(
    f"• Active Priority Threshold Constants: Speed Factor Weight = [{weight_speed:.2f}] | Profit Protection Weight = [{weight_profit:.2f}]")
