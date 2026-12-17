import pandas as pd

wear_mapping = {'none': 0, 'minor': 1/3, 'moderate': 2/3, 'major': 1}

features=["temperature","noise","vibration","visible_wear"]

target="needs_servicing"

def load_data(file_path):
    df=pd.read_csv(file_path)
    return df

def preprocess_data(df):
    df['visible_wear'] = df['visible_wear'].map(wear_mapping)

    X=df[features]
    y=df[target]

    return X,y
