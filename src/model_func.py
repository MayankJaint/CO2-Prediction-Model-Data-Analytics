import joblib
import logging
from . import config
logging.basicConfig(
    level=logging.INFO,
    format = '[%(asctime)s] [%(levelname)s] - %(message)s'
)
def load_random_forest():
    """Safely load the random forest model from the specified path."""
    try:
        logging.info("Attempting to load the random forest model...")
        model = joblib.load(config.RF_MODEL_DIR)
        logging.info("Model ready to Fly") 
        return model
    except FileNotFoundError:
        logging.error(f"Model file not found at {config.RF_MODEL_DIR}.")
        logging.error("Maybe Double check config.py")
        return None
# Success load model logic
def predict_Emission(model, car_features):
    prediction = model.predict(car_features)
    return round(prediction[0], 2)