import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

# Your training data
X_train = np.array([
    [3, 40, 140],  [6, 75, 1300], [4, 55, 110], [2, 20, 80],
    [7, 80, 1200], [1, 25, 90],   [8, 65, 300], [2, 35, 115],
    [3, 45, 120],  [4, 38, 180],  [9, 90, 1000],[1, 18, 85]
])
y_train = np.array([3, 0, 2, 1, 0, 1, 3, 2, 2, 3, 0, 1])

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "rf_balancer_model.pkl")
print("Model trained and saved to rf_balancer_model.pkl")
