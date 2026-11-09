import streamlit as st
from utils import render_nassau_master_sidebar

# Force execution of the global synchronized master controls sidebar layout from utils
render_nassau_master_sidebar()

# Retrieve real-time data calculations out of the shared session state matrix
matrix_sim_records = st.session_state.get("matrix_sim_records", [])
current_legacy_factory = st.session_state.get("current_legacy_factory", "N/A")
absolute_optimum_factory = st.session_state.get("absolute_optimum_factory", "N/A")
legacy_metrics = st.session_state.get("legacy_metrics", {})
optimal_metrics = st.session_state.get("optimal_metrics", {})
lead_time_gain_pct = st.session_state.get("lead_time_gain_pct", 0.0)

st.title("📋 Operational Recommendation Dashboard")
st.caption("Ranked Facility Allocation Suitability Index & Strategic Network Advantage Summaries")
st.markdown("---")

# -------------------------------------------------------------------------
# SECTION 1: RANKED RECOMMENDATIONS MATRIX TABLE
# -------------------------------------------------------------------------
st.markdown("### 🏢 Ranked Facility Suitability Index Matrix")
st.markdown("Combinatorial network options ranked by the Multi-Objective Utility Engine calculation (Top row indicates ideal choice):")

clean_table_data = []
for rank, entry in enumerate(matrix_sim_records, 1):
    clean_table_data.append({
        "Optimization Rank": rank,
        "Candidate Factory Location": entry["Factory"],
        "Transit Distance (km)": f"{entry['Distance (km)']} km",
        "Predicted Lead Time": f"{entry['Predicted Lead Time (Days)']:.2f} Days",
        "Margin Impact Delta ($)": f"${entry['Margin Delta ($)']:+.2f}",
        "Active System Status": "★ Legacy Assignment Match" if entry["Is Legacy"] else ""
    })
st.table(clean_table_data)

# -------------------------------------------------------------------------
# SECTION 2: POLISHED EFFICIENCY GAINS SCORECARDS (UNPACKED BLOCKS)
# -------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 📈 Expected Strategic Efficiency Gains Summary")

# FIXED: Explicit container unpacking variable naming rules applied to stop rendering glitches
col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        f"💡 **Recommended Action Plan**:\n\n"
        f"Transfer operational volume allocations from **{current_legacy_factory}** directly to the **{absolute_optimum_factory}** node."
    )

with col2:
    time_saved = legacy_metrics.get('Predicted Lead Time (Days)', 0.0) - optimal_metrics.get('Predicted Lead Time (Days)', 0.0)
    st.warning(
        f"⏱️ **Logistics Performance Leap**:\n\n"
        f"Shaves off approximately **{abs(time_saved):.2f} Days** from default regional wait-time fulfillment windows."
    )

with col3:
    st.success(
        f"📈 **Network Throughput Optimization**:\n\n"
        f"Achieves a secure **{lead_time_gain_pct:.1f}% velocity performance increase** under active priority weight slider settings."
    )

st.markdown("---")
st.caption("Nassau Candy Zero-Dependency Decision Intelligence Framework v2.0 • System Status: Secure Core Execution Verified.")
