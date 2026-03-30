from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import os

app = Flask(__name__)

# Model path
MODEL_PATH = 'models/model.pkl'

def load_model():
    if os.path.exists(MODEL_PATH):
        try:
            with open(MODEL_PATH, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"Error loading model: {e}")
            return None
    return None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    model = load_model()
    if not model:
        return jsonify({'error': 'Model not trained or not found. Please run train_model.py first.'}), 400

    try:
        # Expected features (13)
        data = request.json
        features = [
            float(data.get('age')),
            float(data.get('sex')),
            float(data.get('cp')),
            float(data.get('trestbps')),
            float(data.get('chol')),
            float(data.get('fbs')),
            float(data.get('restecg')),
            float(data.get('thalach')),
            float(data.get('exang')),
            float(data.get('oldpeak')),
            float(data.get('slope')),
            float(data.get('ca')),
            float(data.get('thal'))
        ]
        
        prediction = model.predict([features])[0]
        # prediction: 0 is No Disease, 1 is Disease
        result = "Disease Detected" if prediction == 1 else "No Disease Detected"
        confidence = max(model.predict_proba([features])[0]) * 100

        return jsonify({
            'prediction': result,
            'confidence': f"{confidence:.2f}%"
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats')
def get_stats():
    import pandas as pd
    if not os.path.exists('data/heart.csv'):
        return jsonify({'error': 'Dataset not found'}), 404
    
    df = pd.read_csv('data/heart.csv')
    df.columns = [col.strip() for col in df.columns]
    
    # 1. Age Distribution (Bins)
    age_bins = [0, 30, 45, 60, 100]
    age_labels = ['0-30', '31-45', '46-60', '60+']
    age_dist = pd.cut(df['age'], bins=age_bins, labels=age_labels).value_counts().sort_index().to_dict()
    
    # 2. Heart Disease by Sex
    # target: 1-Absence, 2-Presence
    sex_disease = df.groupby(['sex', 'heart disease']).size().unstack(fill_value=0).to_dict()
    # sex: 1-Male, 0-Female
    formatted_sex_disease = {
        'Male': {'No Disease': int(sex_disease.get(1, {}).get(1, 0)), 'Disease': int(sex_disease.get(1, {}).get(2, 0))},
        'Female': {'No Disease': int(sex_disease.get(0, {}).get(1, 0)), 'Disease': int(sex_disease.get(0, {}).get(2, 0))}
    }

    # 3. Overall Target Distribution
    target_dist = df['heart disease'].value_counts().to_dict()
    formatted_target = {
        'No Disease': int(target_dist.get(1, 0)),
        'Disease': int(target_dist.get(2, 0))
    }

    return jsonify({
        'ageDistribution': age_dist,
        'sexDisease': formatted_sex_disease,
        'overallDistribution': formatted_target
    })

if __name__ == '__main__':
    app.run(debug=True)
