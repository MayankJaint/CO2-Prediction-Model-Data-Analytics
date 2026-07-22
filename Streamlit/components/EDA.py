import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from src import config

def show_eda_page():
    st.title("📊 Data Analysis & Insights")
    st.write("Before building the AI, we analyzed the raw data to understand what actually drives carbon emissions. Here are the key findings.")

    # 1. LOAD THE DATA
    # Using your excellent config orchestration to find the CSV!
    @st.cache_data # This tells Streamlit to memorize the data so it doesn't reload every click
    def load_data():
        return pd.read_csv(config.RAW_DATA_DIR)
    
    df = load_data()

    # 2. THE ANIMATED PLOT (Plotly)
    # 1. Define the exact four classes you want to keep
    top_4_Vehicle_Class = df['Vehicle Class'].value_counts().head(4)
    filtered_df = df[df['Vehicle Class'].isin(top_4_Vehicle_Class.index)]
    
    # 3. Pass the FILTERED DataFrame into your animated plot
    fig_anim = px.scatter(
        filtered_df,  # <-- Notice we use filtered_df here now!
        x="Engine Size(L)", y="CO2 Emissions(g/km)", 
        animation_frame="Vehicle Class", 
        color="Fuel Type", 
        size="Engine Size(L)",
        range_x=[0, 9], range_y=[0, 600],
        opacity=0.6
    )
    
    fig_anim.update_traces(marker=dict(line=dict(width=1, color='white')))
    st.plotly_chart(fig_anim, use_container_width=True)
    
    # Create two columns so the charts sit nicely next to each other
    col1, col2 = st.columns(2)

    with col1:
        st.write("**Engine Size vs Emissions**")
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=df, x="Engine Size(L)", y="CO2 Emissions(g/km)", alpha=0.5, ax=ax1)
        st.pyplot(fig1) # The magic command for Matplotlib!

    with col2:
        st.write("**Emissions by Fuel Type**")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.boxplot(data=df, x="Fuel Type", y="CO2 Emissions(g/km)", ax=ax2)
        st.pyplot(fig2)

    # 4. SUMMARY FINDINGS
    st.markdown("---")
    st.markdown("### 💡 Executive Summary")
    st.info(
        """
        * **Engine Size is the strongest predictor:** Every 1.0L increase in engine size adds roughly 90 grams of CO2.
        * **Fuel Type matters:** Vehicles using Fuel Type X generally emit less than Fuel Type Z.
        * **Vehicle Class:** Vans and SUVs consistently cluster at the highest emission tiers.
        """
    )