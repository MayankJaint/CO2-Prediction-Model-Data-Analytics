import streamlit as st
from src import config
from Streamlit.components import Model
from Streamlit.components import EDA


# 1. PAGE SETUP
st.set_page_config(page_title="CO2 Predictor", page_icon="🦖")
#-----------------------
#      SIDE BAR 
#-----------------------
# Pass the config variables directly into the list without quotes
user_choice = st.sidebar.radio(
    "Navigation", 
    options=["Data Analysis", "Prediction Model"] 
)
#-----------------------------
#      SIDEBAR VIDEO
#-----------------------------
st.sidebar.video(config.VID,
    autoplay=True, 
    muted=True, 
    loop=True)
# ---------------------------------------------------------
# PAGE 1: DATA ANALYSIS
# ---------------------------------------------------------
if user_choice == "Data Analysis":
    EDA.show_eda_page()
    

    
# ---------------------------------------------------------
# PAGE 2: THE ML MODEL
# ---------------------------------------------------------
elif user_choice == "Prediction Model":    
    Model.show_ml_page()