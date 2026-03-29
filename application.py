import pickle
import os
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify
from src.logger import get_logger
from src.feature_store import RedisFeatureStore
from sklearn.preprocessing import StandardScaler
from prometheus_client import start_http_server, Counter

from evidently.report import Report
from evidently.metric_preset import DataDriftPreset

logger = get_logger(__name__)

app = Flask(__name__, template_folder="templates")

prediction_count = Counter("prediction_count", "Number of prediction count")
drift_count = Counter("drift_count", "Number of times data drift is detected")

MODEL_PATH = os.path.join("artifacts", "models", "random_forest_model.pkl")
with open(MODEL_PATH, "rb") as model_file:
    model = pickle.load(model_file)

FEATURES_NAMES = [
    'Age', 'Fare', 'Pclass', 'Sex', 'Embarked', 'Familysize', 'Isalone',
    'HasCabin', 'Title', 'Pclass_Fare', 'Age_Fare'
]

feature_store = RedisFeatureStore()
scaler = StandardScaler()

report = Report(metrics=[DataDriftPreset()])

def fit_scaler_on_ref_data():
    entity_ids = feature_store.get_all_entity_ids()
    all_features = feature_store.get_batch_features(entity_ids)
    all_features_df = pd.DataFrame.from_dict(all_features, orient='index')
    all_features_df = all_features_df[FEATURES_NAMES]
    scaler.fit(all_features_df)
    scaled_data = scaler.transform(all_features_df)
    return pd.DataFrame(scaled_data, columns=FEATURES_NAMES)

historical_data = fit_scaler_on_ref_data()
report.run(reference_data=historical_data, current_data=historical_data)

batch_data = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    global batch_data
    try:
        data = request.form

        Age = float(data["Age"])
        Fare = float(data["Fare"])
        Pclass = int(data["Pclass"])
        Sex = int(data["Sex"])
        Embarked = int(data["Embarked"])
        Familysize = int(data["Familysize"])
        Isalone = int(data["Isalone"])
        HasCabin = int(data["HasCabin"])
        Title = int(data["Title"])
        Pclass_Fare = float(data["Pclass_Fare"])
        Age_Fare = float(data["Age_Fare"])

        features = pd.DataFrame(
            [[Age, Fare, Pclass, Sex, Embarked, Familysize, Isalone,
              HasCabin, Title, Pclass_Fare, Age_Fare]],
            columns=FEATURES_NAMES
        )

        features_scaled = scaler.transform(features)
        features_scaled = pd.DataFrame(features_scaled, columns=FEATURES_NAMES)

        batch_data.append(features_scaled)

        if len(batch_data) >= 50:
            batch_df = pd.concat(batch_data)
            report.run(reference_data=historical_data, current_data=batch_df)
            result = report.as_dict()
            is_drift = result['metrics'][0]['result'].get('dataset_drift', False)

            if is_drift:
                logger.info("Drift detected...")
                drift_count.inc()

            batch_data = []

        prediction = model.predict(features)[0]
        prediction_count.inc()

        result_text = 'Survived' if prediction == 1 else "Did not survive"

        return render_template(
            'index.html',
            prediction_text=f"The prediction is {result_text}"
        )

    except Exception as e:
        logger.error(str(e))
        return jsonify({"error": str(e)})

@app.route('/metrics')
def metrics():
    from prometheus_client import generate_latest
    from flask import Response
    return Response(generate_latest(), content_type='text/plain')

if __name__ == "__main__":
    start_http_server(8000)
    app.run(debug=True, host='0.0.0.0', port=5000)