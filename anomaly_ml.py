from sklearn.ensemble import IsolationForest
import numpy as np

def detect_anomaly(packet_sizes):

    data = np.array(packet_sizes).reshape(-1,1)

    model = IsolationForest(contamination=0.1)

    model.fit(data)

    predictions = model.predict(data)

    anomalies = []

    for i,p in enumerate(predictions):
        if p == -1:
            anomalies.append(packet_sizes[i])

    return anomalies
