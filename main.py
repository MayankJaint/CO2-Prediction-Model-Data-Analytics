import logging
from src import model_func
from src import data_prep
def main():
    print(" Welcome to AI CO2 Emission Predictor 🛺")
    print("-"*50)
    print("Let me Call Our Model to Action 😉")
    #-------------------------------
    #       load Random Forest
    #-------------------------------
    model = model_func.load_random_forest()
    # if model loads failed 
    if model is None:
        print("Sorry our model is gone to Bear shop Please check out logs")
        return
    print("Model is at your Service")
    #------------------------------------------
    # TESTING WITH RANDOM INPUTS
    #------------------------------------------
    test_engine = 2.4
    test_fuel = "Z" # Premium Gasoline
    test_class = "SUV"
    
    print(f"Input Specs -> Engine: {test_engine}L | Fuel: {test_fuel} | Class: {test_class}")
    clean_data = data_prep.prepare_car_data(test_engine, test_fuel, test_class)
    
    # 4. THE ROBOT PREDICTS
    
    final_prediction = model_func.predict_Emission(model, clean_data)
    
    # 5. THE FINAL RESULT
    print("-" * 50)
    print(f"🎯 PREDICTED CO2 EMISSIONS: {final_prediction} g/km 🎯")
    print("-" * 50)

# This standard Python line just tells the script to run the main() function when we start it
if __name__ == "__main__":
    main()    
