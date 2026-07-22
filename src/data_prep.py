import pandas as pd
import logging 
EXPECTED_COLUMNS = ['Engine Size(L)', 'Vehicle Class_Pickup Truck', 'Vehicle Class_SUV', 'Vehicle Class_Special Purpose', 'Vehicle Class_Station Wagon', 'Vehicle Class_Van', 'Fuel Type_E', 'Fuel Type_N', 'Fuel Type_X', 'Fuel Type_Z']
#----------------------------------------
#       DATA INJESTION & ENCODING           
#----------------------------------------
def prepare_car_data(engine_size, fuel_type, vehicle_class):
    """Transforms raw data to model feedable data.."""
    logging.info(f"Translating data: {engine_size}, {fuel_type}, {vehicle_class}...")
    input_dict = {col: False for col in EXPECTED_COLUMNS}
    input_dict['Engine Size(L)'] = float(engine_size)
    fuel_col_name = f"Fuel Type_{fuel_type}"
    class_col_name = f"Vehicle Class_{vehicle_class}"
    if fuel_col_name in input_dict:
        input_dict[fuel_col_name] = True
    else:
        logging.warning(f"Unrecognised Fuel {fuel_type}")
    if class_col_name in input_dict:
        input_dict[class_col_name] = True
    else:
        logging.warning(f"Unrecognised Vehicle Class {vehicle_class}")
    clean_dataframe = pd.DataFrame([input_dict])
    logging.info(f"Data Successfully Transformed: {clean_dataframe}")
    return clean_dataframe