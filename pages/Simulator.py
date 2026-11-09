import streamlit as st
import pandas as pd
from utils import render_nassau_master_sidebar, df_orders

render_nassau_master_sidebar()

matrix_sim_records = st.session_state.get("matrix_sim_records", [])
ui_product = st.session_state.get("ui_product", "N/A")
ui_region = st.session_state.get("ui_region", "N/A")

st.title("📊 Factory Optimization Simulator")
st.markdown("---")
st.subheader("Fulfillment Network Latency Simulation Chart")
chart_data = {x["Factory"]: x["Predicted Lead Time (Days)"] for x in matrix_sim_records}
st.bar_chart(chart_data, x_label="Processing Factory Facility", y_label="Predicted Lead Time (Days)")

st.subheader("Factual Shipping Records Lookup")
if not df_orders.empty:
    filtered_historical = df_orders[(df_orders["Product Name"] == ui_product) & (df_orders["Region"] == ui_region)]
    if not filtered_historical.empty:
        st.dataframe(filtered_historical[["Order ID", "Order Date", "Ship Date", "Sales", "Units", "Gross Profit", "Lead Time"]], use_container_width=True)
    else:
        st.caption("No historical dataset items match this specific product-to-region path combination.")
