# 🚛💨 AI CO2 Emissions Predictor

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://co2-predictor-mayank.streamlit.app/)

A modular Streamlit web application that performs exploratory data analysis (EDA) and predicts vehicle CO2 emissions based on engine size, fuel type, and vehicle class.
A modular Streamlit web application that performs exploratory data analysis (EDA) and predicts vehicle CO2 emissions based on engine size, fuel type, and vehicle class. 

## 🌟 Features
* **Interactive EDA Dashboard:** Explores carbon emission trends using Plotly animated scatter plots and Matplotlib/Seaborn visualizations.
* **Machine Learning Engine:** Leverages trained machine learning models to predict CO2 outputs in real-time based on user-provided vehicle specifications.
* **Modular Architecture:** Built with enterprise-level separation of concerns, isolating UI components, configuration, and machine learning logic.
* **Custom UI/UX:** Features a custom dark-mode aesthetic with interactive tooltips, organized input tiles, and an auto-playing demo video.

---

## 📂 Project Structure

This project follows a professional directory orchestration to keep code clean and maintainable:

```text
CO2/
├── .streamlit/
│   └── config.toml               # Custom global UI theme
├── data/                     
│   ├── processed/                # Cleaned data for training
│   │   ├── Feature_Engg.csv
│   │   └── Preprocessed_data.csv
│   ├── raw/                      # Original dataset
│   │   └── co2.csv
│   └── __init__.py
├── logs/                         # Execution and error logs
├── models/                       # Pickled machine learning models
│   ├── __init__.py
│   ├── Linear_Regression.pkl     
│   └── Random_Forest.pkl         
├── notebook/                     # Jupyter notebooks for exploration
│   ├── __init__.py
│   └── Model_Training.ipynb      
├── src/                          # Backend logic and utilities
│   ├── __pycache__/
│   ├── __init__.py
│   ├── config.py                 # Master rulebook and file path orchestration
│   ├── data_prep.py              # Data cleaning and feature engineering
│   └── model_func.py             # Model loading and inference functions
├── Streamlit/                    # Frontend and UI assets
│   ├── __pycache__/
│   ├── assests/                  
│   │   └── CAR.mp4               # Demo video
│   └── components/               # Streamlit page UI modules
│       ├── __pycache__/
│       ├── __init__.py
│       ├── EDA.py                # Data visualization dashboard
│       └── Model.py              # ML prediction form
├── .gitignore                    # Git ignore rules
├── app.py                        # Main Streamlit switchboard
├── main.py                       # Main execution script
├── README.md                     # Project documentation
└── requirements.txt              # Python dependencies

---

## 🚀 Installation & Setup

**1. Clone the repository**
```bash

cd CO2-Emissions-Predictor
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the application**
```bash
streamlit run app.py
```

---

## 🛠️ Tech Stack
* **Frontend:** Streamlit
* **Data Manipulation:** Pandas, NumPy
* **Data Visualization:** Plotly Express, Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn Random Forest
* **Architecture:** Pathlib (Dynamic Path Orchestration)

---

## 💡 Usage
1. Use the **Sidebar Navigation** to switch between the Data Analysis and ML Model pages.
2. On the **EDA Page**, press play on the animated chart to see how emissions change across vehicle classes.
3. On the **ML Model Page**, input a vehicle's engine size, fuel type (X, Z, D, E, N), and class to instantly generate a CO2 emission prediction.

---

## 📜 License
This project is open-source and available under the [MIT License](LICENSE).
