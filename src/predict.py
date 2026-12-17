import joblib#saving and loading ML models
import pandas as pd


wear_mapping = {'none': 0, 'minor': 1/3, 'moderate': 2/3, 'major': 1}


model=joblib.load("models/deploy_model.pkl")

def predict_new(temperature,noise,vibration,visible_wear):
    wear_value=wear_mapping.get(visible_wear)

    input_data=pd.DataFrame([{"temperature":temperature,"noise":noise,"vibration":vibration,"visible_wear":wear_value}])

    prediction=model.predict(input_data)[0]

    return prediction


