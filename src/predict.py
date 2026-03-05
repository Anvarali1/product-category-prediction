import numpy as np

def predict_category(model,price,brand,event_type,views):

    data = np.array([[price,brand,event_type,views]])

    prediction = model.predict(data)

    proba = model.predict_proba(data).max()

    return prediction[0], proba