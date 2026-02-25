import numpy as np
from sklearn.ensemble import RandomForestClassifier

X = np.array([
    [1,0,0,0,0,0.1,0.1],
    [3,1,1,1,2,0.8,0.6],
    [2,0,1,0,1,0.4,0.3],
    [5,1,1,1,3,1.0,0.9],
    [1,0,0,0,0,0.1,0.2],
    [4,1,0,1,2,0.7,0.5]
])

y = np.array([0,1,0,1,0,1])

model = RandomForestClassifier()
model.fit(X, y)

def predict_risk(features):
    input_vector = np.array([[
        features["num_platforms_found"],
        features["email_exposed"],
        features["location_exposed"],
        features["employer_exposed"],
        features["bio_sensitivity_score"],
        features["username_reuse_score"],
        features["account_density"]
    ]])

    probability = model.predict_proba(input_vector)[0][1] * 100

    if probability < 30:
        level = "Low"
    elif probability < 70:
        level = "Medium"
    else:
        level = "High"

    return round(probability, 2), level