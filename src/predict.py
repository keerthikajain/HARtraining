"""
predict.py – HAR Router prediction logic (CLUSTER ROUTING VERSION)
"""

import os
import numpy as np
import joblib

MODELS_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

# Load models
scaler = joblib.load(os.path.join(MODELS_DIR, "scaler.pkl"))
pca    = joblib.load(os.path.join(MODELS_DIR, "pca.pkl"))
kmeans = joblib.load(os.path.join(MODELS_DIR, "kmeans.pkl"))

# Load cluster-specific models
cluster_models = {}

for i in range(6):   # because you trained 6 clusters
    path = os.path.join(MODELS_DIR, f"model_cluster_{i}.pkl")
    
    if os.path.exists(path):
        cluster_models[i] = joblib.load(path)

print("Loaded cluster models:", cluster_models.keys())
print("[models] All models loaded successfully.")

# Label mapping
activity_map = {
    1: "WALKING",
    2: "WALKING_UPSTAIRS",
    3: "WALKING_DOWNSTAIRS",
    4: "SITTING",
    5: "STANDING",
    6: "LAYING"
}


def predict_activity(input_data: list) -> dict:

    print("DEBUG: CLUSTER ROUTING RUNNING")

    X = np.array(input_data).reshape(1, -1)

    X_scaled = scaler.transform(X)
    X_pca = pca.transform(X_scaled)

    # Step: predict cluster
    cluster = int(kmeans.predict(X_pca)[0])
    print("Routing to cluster:", cluster)

    # Step: select model based on cluster
    if cluster not in cluster_models:
        raise ValueError(f"No model found for cluster {cluster}")

    model = cluster_models[cluster]

    # Step: prediction
    activity_encoded = model.predict(X_pca)[0]
    activity = activity_map.get(int(activity_encoded), "UNKNOWN")

    # Step: probabilities
    proba = model.predict_proba(X_pca)[0]
    class_labels_encoded = model.classes_

    class_labels = [
        activity_map.get(int(label), "UNKNOWN")
        for label in class_labels_encoded
    ]

    probabilities = {
        label: round(float(prob), 4)
        for label, prob in zip(class_labels, proba)
    }

    return {
        "predicted_activity": activity,
        "cluster": cluster,
        "probabilities": probabilities,
    }