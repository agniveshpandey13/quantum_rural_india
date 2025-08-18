import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import plotly.express as px

# ==============================
# PAGE CONFIGURATION
# ==============================
st.set_page_config(page_title="Rural Supply Chain Quantum Visualizer",
                   layout="wide")

st.title("🚚 Rural India Supply Chain – Quantum Scenario Visualizer")
st.markdown("""
Upload supply chain data, run optimization, and visualize **before vs after** scenarios.
""")

# ==============================
# DATA UPLOAD
# ==============================
uploaded_file = st.file_uploader("📂 Upload CSV file (name, lat, lon, demand, supply, cost)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(r"C:\Users\dell\Desktop\model-rural\villages_supply_chain.csv")
    st.subheader("📊 Data Preview")
    st.dataframe(df)

    # ==============================
    # BASELINE MAP
    # ==============================
    st.subheader("🗺 Baseline Supply Chain Network")
    m1 = folium.Map(location=[df['lat'].mean(), df['lon'].mean()], zoom_start=6)
    for _, row in df.iterrows():
        folium.Marker(
            [row['lat'], row['lon']],
            popup=f"{row['name']}<br>Demand: {row['demand']}<br>Supply: {row['supply']}",
            icon=folium.Icon(color="blue")
        ).add_to(m1)
    st_folium(m1, width=700, height=500)

    # ==============================
    # COST DISTRIBUTION (Baseline)
    # ==============================
    if 'cost' in df.columns:
        fig1 = px.histogram(df, x="cost", nbins=10,
                            title="Baseline Transport Cost Distribution")
        st.plotly_chart(fig1, use_container_width=True)

    # ==============================
    # SCENARIO SIMULATION
    # ==============================
    st.subheader("⚙ Run Optimization Scenario")
    scenario_name = st.text_input("Scenario Name", "Optimized Network")
    if st.button("Run Optimization"):
        # Placeholder for your quantum transpiler output
        # You will replace this with your real optimization results
        optimized_df = df.copy()
        optimized_df['cost'] = optimized_df['cost'] * 0.85  # Assume 15% cost saving
        optimized_df['status'] = "optimized"

        st.success(f"✅ Scenario '{scenario_name}' completed using Quantum Optimization.")

        # ==============================
        # OPTIMIZED MAP
        # ==============================
        st.subheader("🗺 Optimized Supply Chain Network")
        m2 = folium.Map(location=[df['lat'].mean(), df['lon'].mean()], zoom_start=6)
        for _, row in optimized_df.iterrows():
            folium.Marker(
                [row['lat'], row['lon']],
                popup=f"{row['name']}<br>Demand: {row['demand']}<br>Supply: {row['supply']}",
                icon=folium.Icon(color="green")
            ).add_to(m2)
        st_folium(m2, width=700, height=500)

        # ==============================
        # COST DISTRIBUTION (Optimized)
        # ==============================
        fig2 = px.histogram(optimized_df, x="cost", nbins=10,
                            title="Optimized Transport Cost Distribution")
        st.plotly_chart(fig2, use_container_width=True)

        # ==============================
        # KPI COMPARISON
        # ==============================
        st.subheader("📈 KPI Comparison")
        col1, col2, col3 = st.columns(3)
        baseline_cost = df['cost'].sum()
        optimized_cost = optimized_df['cost'].sum()
        col1.metric("Total Cost (Baseline)", f"{baseline_cost:,.2f} INR")
        col2.metric("Total Cost (Optimized)", f"{optimized_cost:,.2f} INR",
                    delta=f"-{(baseline_cost - optimized_cost):,.2f} INR")
        col3.metric("Cost Reduction (%)", f"{((baseline_cost - optimized_cost) / baseline_cost * 100):.2f}%")

else:
    st.info("⬆ Please upload your CSV to start.")


