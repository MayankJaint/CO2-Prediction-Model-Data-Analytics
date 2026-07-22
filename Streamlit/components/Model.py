import streamlit as st
from src import config
from src import model_func
from src import data_prep

def show_ml_page():
    st.title(" AI CO2 Emission Predictor🚛💨")
    model = model_func.load_random_forest()

    if model is None:
        st.error("❌ Critical Error: Could not load the AI model. Check the logs.")
    else:
        st.success("✅ AI Engine is online and ready.")
    
    # 3. BUILD THE USER INTERFACE (The Web Form)
    st.markdown("### Vehicle Specifications")
    
    # Create a row of three columns for our inputs
    col1, col2, col3 = st.columns(3)
    
    # Wrap the inputs in a sleek bordered card
    with st.container(border=True):
        st.markdown("#### ⚙️ Vehicle Specifications")
        col1, col2, col3 = st.columns(3)

        with col1:
            input_engine = st.number_input("Engine Size (L)", value=2.4, step=0.1)
        with col2:
            input_fuel = st.selectbox("Fuel Type", options=["X", "Z", "D", "E", "N"])
        with col3:
            input_class = st.selectbox(
                "Vehicle Class", 
                options=["SUV", "Pickup Truck", "Station Wagon", "Van"]
            )
    # 4. THE PREDICT BUTTON
    st.markdown("---")
    if st.button("Predict CO2 Emissions", use_container_width=True):
        
        # THE BOUNCER: We only need to check the engine size!
        # Streamlit's selectbox already protects the fuel and class inputs.
        if input_engine > 8.0 or input_engine < 0.5:
            st.error("😂 Nice try. Fail a bot test, come back, and fill in correct values!Fill only (0-8) in Engine")
                
        else:
            # If the number is safe, the cashier translates...
            clean_data = data_prep.prepare_car_data(input_engine, input_fuel, input_class)
            
            # ...and the robot predicts!
            final_prediction = model_func.predict_Emission(model, clean_data)
            
            # Display the final result
            st.success(f"### 🎯 Predicted CO2 Emissions: {final_prediction} g/km")
            st.metric(
                    label="🎯 Predicted CO2 Emissions", 
                    value=f"{final_prediction} g/km",
                    delta="High Impact" if final_prediction > 250 else "Eco-Friendly",
                    delta_color="inverse" # Makes high emissions red, low emissions green!
                )