# Heart Disease Prediction Flask Web App

This application uses a Random Forest Classifier to predict the presence of heart disease based on 13 clinical features.

## Prerequisites
- Python 3.8+
- pip

## Setup Instructions

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Train the Model**:
    Before running the web app, you must train the machine learning model.
    ```bash
    python train_model.py
    ```
    This will generate a `models/model.pkl` file.

3.  **Run the Web Application**:
    ```bash
    python app.py
    ```
    The application will be available at `http://127.0.0.1:5000`.

## Features
- **Predictive Model**: Uses scikit-learn's Random Forest.
- **Web Interface**: Simple and intuitive form for entering patient data.
- **Real-time Prediction**: Provides instant feedback on disease presence.

## Project Structure
- `app.py`: Flask application server.
- `train_model.py`: Script for training and saving the ML model.
- `data/heart.csv`: Dataset used for training.
- `models/`: Directory where the trained model is stored.
- `templates/`: HTML templates for the web interface.
- `static/`: CSS and JS assets.
