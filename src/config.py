import os
from pathlib import Path

#Anchor path
ROOT_DIR = Path(__file__).resolve().parent.parent
#--------------------------------------------------
DATA_DIR = ROOT_DIR / "data"
LOGS_DIR = ROOT_DIR / "logs"
MODEL_DIR = ROOT_DIR / "models"
STREAMLIT_DIR = ROOT_DIR / "Streamlit"
#--------------------------------------------------
RAW_DATA_DIR = DATA_DIR / "raw" / "co2.csv"
FEATURES_DATA_DIR = DATA_DIR / "processed" / "Feature_Engg.csv"
PREPROCESSED_DATA_DIR = DATA_DIR / "processed" / "Preprocessed_data.csv"
LR_MODEL_DIR = MODEL_DIR / "Linear_Regression.pkl"
RF_MODEL_DIR = MODEL_DIR / "Random_Forest.pkl"
#--------------------------------------------------
RF = STREAMLIT_DIR / "components" / "Model.py"
EDA = STREAMLIT_DIR / "components" / "EDA.py"
VID = STREAMLIT_DIR / "assests" / "CAR.mp4"
#--------------------------------------------------