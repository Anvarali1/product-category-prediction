import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_data():

    df = pd.read_csv("data/processed/cleaned_data.csv")

    return df


def encode_data(df):

    le_brand = LabelEncoder()
    le_event = LabelEncoder()
    le_category = LabelEncoder()

    df["brand"] = le_brand.fit_transform(df["brand"])
    df["event_type"] = le_event.fit_transform(df["event_type"])
    df["category"] = le_category.fit_transform(df["category"])

    return df