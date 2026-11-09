import math
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Nassau Candy Decision Intelligence",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------------------------
# GLOBAL LOGISTICAL NETWORK INFRASTRUCTURE CONFIGURATIONS
# -------------------------------------------------------------------------
FACTORIES = {
    "Lot's O' Nuts": {"lat": 32.881893, "lon": -111.768036, "base_cost_multiplier": 1.15},
    "Wicked Choccy's": {"lat": 32.076176, "lon": -81.088371, "base_cost_multiplier": 1.05},
    "Sugar Shack": {"lat": 48.119140, "lon": -96.181150, "base_cost_multiplier": 1.00},
    "Secret Factory": {"lat": 41.446333, "lon": -90.565487, "base_cost_multiplier": 1.10},
    "The Other Factory": {"lat": 35.117500, "lon": -89.971107, "base_cost_multiplier": 1.08},
}

REGIONS_COORDS = {
    "Atlantic": {"lat": 40.00, "lon": -74.50},
    "Gulf": {"lat": 30.00, "lon": -90.00},
    "Interior": {"lat": 38.50, "lon": -97.00},
    "Pacific": {"lat": 37.00, "lon": -120.00},
}


def calculate_haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371.0
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = math.sin(d_lat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(
        d_lon / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


@st.cache_data
def load_historical_ledger_file():
    try:
        df = pd.read_csv("nassau_candy_orders.csv")
        df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d-%m-%Y", errors="coerce")
        df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d-%m-%Y", errors="coerce")
        df["Lead Time"] = (df["Ship Date"] - df["Order Date"]).dt.days
        return df.dropna(subset=["Lead Time"])
    except Exception:
        return pd.DataFrame()


df_orders = load_historical_ledger_file()


# -------------------------------------------------------------------------
# PERSISTENT SIDEBAR INJECTION METHOD (CALLED BY MAIN HUB & ALL PAGES)
# -------------------------------------------------------------------------
def render_nassau_master_sidebar():
    st.sidebar.title("Nassau Engine Controls")
    st.sidebar.markdown("---")

    product_options = sorted(df_orders["Product Name"].dropna().unique().tolist()) if not df_orders.empty else [
        "Wonka Bar - Nutty Crunch Surprise"]
    region_options = list(REGIONS_COORDS.keys())
    ship_options = ["Standard Class", "Second Class", "First Class", "Same Day"]

    selected_prod = st.sidebar.selectbox("🎯 Select Target Product", product_options, key="sb_product")
    selected_reg = st.sidebar.selectbox("🗺️ Customer Destination Region", region_options, key="sb_region")
    selected_ship = st.sidebar.selectbox("⚡ Contracted Ship Mode", ship_options, key="sb_ship")

    st.sidebar.markdown("---")
    st.sidebar.markdown("### ⚖️ Optimization Priority Slider")

    w_profit = st.sidebar.slider("Priority Focus (Speed vs Profit)", min_value=0.0, max_value=1.0, value=0.50,
                                 step=0.05, key="sb_slider")
    w_speed = 1.0 - w_profit

    # Factory Product Division Mapping Routing Configuration
    current_legacy_factory = "Lot's O' Nuts"
    for prod_name, details in {
        "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts", "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
        "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",
        "Wonka Bar - Milk Chocolate": "Wicked Choccy's", "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",
        "Laffy Taffy": "Sugar Shack", "SweeTARTS": "Sugar Shack", "Nerds": "Sugar Shack", "Fun Dip": "Sugar Shack",
        "Fizzy Lifting Drinks": "Sugar Shack",
        "Everlasting Gobstopper": "Secret Factory", "Lickable Wallpaper": "Secret Factory",
        "Wonka Gum": "Secret Factory",
        "Hair Toffee": "The Other Factory", "Kazookles": "The Other Factory"
    }.items():
        if selected_prod == prod_name:
            current_legacy_factory = details

    dest_lat = REGIONS_COORDS[selected_reg]["lat"]
    dest_lon = REGIONS_COORDS[selected_reg]["lon"]

    matrix_sim_records = []
    absolute_optimum_factory = current_legacy_factory
    highest_utility_score = float("inf")
    ship_base_days = {"Standard Class": 5.5, "Second Class": 3.5, "First Class": 1.8, "Same Day": 0.5}[selected_ship]

    for factory_node, details in FACTORIES.items():
        distance_km = calculate_haversine_distance(details["lat"], details["lon"], dest_lat, dest_lon)
        simulated_lead_time = max(0.5, round(ship_base_days + (distance_km / 750.0), 2))
        margin_erosion_delta = round((details["base_cost_multiplier"] - 1.00) * 120.0, 2)
        utility_score = (simulated_lead_time * w_speed * 15.0) + (margin_erosion_delta * w_profit * 8.0)

        matrix_sim_records.append({
            "Factory": factory_node, "Distance (km)": round(distance_km, 1),
            "Predicted Lead Time (Days)": simulated_lead_time, "Margin Delta ($)": round(-margin_erosion_delta, 2),
            "Utility Score": utility_score, "Is Legacy": factory_node == current_legacy_factory
        })

        if utility_score < highest_utility_score:
            highest_utility_score = utility_score
            absolute_optimum_factory = factory_node

    matrix_sim_records = sorted(matrix_sim_records, key=lambda x: x["Utility Score"])
    legacy_metrics = next(x for x in matrix_sim_records if x["Factory"] == current_legacy_factory)
    optimal_metrics = next(x for x in matrix_sim_records if x["Factory"] == absolute_optimum_factory)
    lead_time_gain_pct = max(0.0, (
                (legacy_metrics["Predicted Lead Time (Days)"] - optimal_metrics["Predicted Lead Time (Days)"]) /
                legacy_metrics["Predicted Lead Time (Days)"]) * 100)

    # Broadcast computational metrics downstream to pages session matrix
    st.session_state["ui_product"] = selected_prod
    st.session_state["ui_region"] = selected_reg
    st.session_state["ui_ship_mode"] = selected_ship
    st.session_state["weight_profit"] = w_profit
    st.session_state["weight_speed"] = w_speed
    st.session_state["current_legacy_factory"] = current_legacy_factory
    st.session_state["absolute_optimum_factory"] = absolute_optimum_factory
    st.session_state["matrix_sim_records"] = matrix_sim_records
    st.session_state["legacy_metrics"] = legacy_metrics
    st.session_state["optimal_metrics"] = optimal_metrics
    st.session_state["lead_time_gain_pct"] = lead_time_gain_pct


# Run initial execution layer
render_nassau_master_sidebar()

# --- MAIN HUB PRESENTATION LAYOUT ---
st.title("🍬 Nassau Candy Decision Intelligence Platform")
st.markdown("---")
st.markdown("""
### 🚀 Systems Workspace Welcome Directive
Use the left sidebar navigation control links to view the system dashboard modules:
* **📊 Factory Optimization Simulator:** Review full candidate node prediction latency metrics.
* **🔄 What-If Scenario Analysis:** Compare routing paths and parameter weight changes.
* **📋 Recommendation Dashboard:** View ranked facility suitability indices and efficiency summaries.
* **⚠️ Risk & Impact Panel:** Inspect automated safe horizon guardrails and margin metrics logs.
""")

st.markdown("<br>", unsafe_allow_html=True)

# FIXED: Native grid layout columns unpacking syntax to prevent container faults
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Factual Records Cleaned & Processed", f"{len(df_orders):,}")
with col2:
    st.metric("Active Catalog Item Filter Focus", st.session_state["ui_product"])
with col3:
    st.metric("Max Latency Optimization Cap", f"{st.session_state['lead_time_gain_pct']:.1f}% Days Saved")
