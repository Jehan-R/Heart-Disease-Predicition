import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle
import os

# Create models directory if it doesn't exist
if not os.path.exists('models'):
    os.makedirs('models')

print("Loading dataset...")
# Load the dataset
# Columns: age,sex ,chest pain type,resting blood pressure,serum cholestoral,fasting blood sugar,
# resting electrocardiographic results,max heart rate,exercise induced angina,oldpeak,
# ST segment,major vessels,thal,heart disease
df = pd.read_csv('data/heart.csv')

# Clean column names (remove leading/trailing spaces)
df.columns = [col.strip() for col in df.columns]

print(f"Dataset columns: {df.columns.tolist()}")

# Map target 'heart disease' (1 for Absence, 2 for Presence) to (0, 1)
# Checking unique values just in case
unique_targets = df['heart disease'].unique()
print(f"Unique targets found: {unique_targets}")

# Assuming 1 is No Disease, 2 is Disease based on common UCI sets
# We want 0 = No Disease, 1 = Disease
df['heart disease'] = df['heart disease'].map({1: 0, 2: 1})

# Features and Target
X = df.drop('heart disease', axis=1)
y = df['heart disease']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training Random Forest Classifier...")
# Initialize and train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Save the model
model_path = 'models/model.pkl'
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"Model saved to {model_path}")
