import os
import joblib
import pandas as pd
import numpy as np
from django.conf import settings
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report
from .models import Enquiry

class PropertyPredictor:
    def __init__(self):
        # Path to save the trained model
        self.model_path = os.path.join(settings.BASE_DIR, 'property_model.pkl')
        self.model = self._load_model()

    def _load_model(self):
        """Load model if exists, else return None"""
        if os.path.exists(self.model_path):
            return joblib.load(self.model_path)
        return None

    def train(self):
        """Fetches data from DB, preprocesses, trains, and saves model"""
        # 1. Fetch Data
        queryset = Enquiry.objects.all()
        if not queryset.exists():
            return {"error": "No data available to train"}

        df = pd.DataFrame(list(queryset.values()))

        # 2. Define Features (X) and Target (y)
        features = ['age', 'income', 'city', 'property_type', 'budget', 'follow_up', 'site_visited']
        X = df[features]
        y = df['booked']

        # 3. Create Preprocessing Pipeline
        # Numeric columns need scaling
        numeric_features = ['age', 'income', 'budget', 'follow_up']
        # Categorical columns need One-Hot Encoding
        categorical_features = ['city', 'property_type', 'site_visited']

        preprocessor = ColumnTransformer(
            transformers=[
                ('num', StandardScaler(), numeric_features),
                ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
            ])

        # 4. Create the full Pipeline (Preprocessing + Model)
        clf = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
        ])

        # 5. Train
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        clf.fit(X_train, y_train)

        # 6. Evaluate
        y_pred = clf.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred, output_dict=True)

        # 7. Save
        joblib.dump(clf, self.model_path)
        self.model = clf # Update current instance

        return {
            "status": "Training Complete",
            "accuracy": accuracy,
            "metrics": report
        }

    def predict(self, input_data):
        """Predicts outcome for single dictionary input"""
        if not self.model:
            return {"error": "Model not trained yet"}

        # Convert dictionary to DataFrame (requires list of dicts)
        input_df = pd.DataFrame([input_data])
        
        # Predict
        prediction = self.model.predict(input_df)[0]
        probability = self.model.predict_proba(input_df)[0][1]

        return {
            "result": "Interested" if prediction else "Not Interested",
            "purchase_probability": round(probability * 100, 2),
            "raw_prediction": int(prediction)
        }