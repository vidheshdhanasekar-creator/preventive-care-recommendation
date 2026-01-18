"""
Machine Learning Service for Risk Prediction
"""

import joblib
import numpy as np
import os
from typing import Dict, Tuple

class MLService:
    def __init__(self, models_path: str = None):
        if models_path is None:
            # Get absolute path to models directory
            current_dir = os.path.dirname(os.path.abspath(__file__))
            models_path = os.path.join(current_dir, "..", "..", "..", "ml_training", "models")
            models_path = os.path.normpath(models_path)
        self.models_path = models_path
        self.models = {}
        self.scalers = {}
        self.features = {}
        self.load_models()
    
    def load_models(self):
        """Load all trained models"""
        try:
            # Diabetes model
            self.models['diabetes'] = joblib.load(os.path.join(self.models_path, 'diabetes_model.pkl'))
            self.scalers['diabetes'] = joblib.load(os.path.join(self.models_path, 'diabetes_scaler.pkl'))
            self.features['diabetes'] = joblib.load(os.path.join(self.models_path, 'diabetes_features.pkl'))
            
            # Heart disease model
            self.models['heart_disease'] = joblib.load(os.path.join(self.models_path, 'heart_disease_model.pkl'))
            self.scalers['heart_disease'] = joblib.load(os.path.join(self.models_path, 'heart_disease_scaler.pkl'))
            self.features['heart_disease'] = joblib.load(os.path.join(self.models_path, 'heart_disease_features.pkl'))
            
            # Hypertension model
            self.models['hypertension'] = joblib.load(os.path.join(self.models_path, 'hypertension_model.pkl'))
            self.scalers['hypertension'] = joblib.load(os.path.join(self.models_path, 'hypertension_scaler.pkl'))
            self.features['hypertension'] = joblib.load(os.path.join(self.models_path, 'hypertension_features.pkl'))
            
            print("✓ All ML models loaded successfully")
        except Exception as e:
            print(f"Error loading models: {e}")
            raise
    
    def prepare_features(self, health_data: Dict, feature_list: list) -> np.ndarray:
        """Prepare features for prediction"""
        features = []
        for feature in feature_list:
            if feature in health_data:
                features.append(health_data[feature])
            else:
                features.append(0)  # Default value
        return np.array(features).reshape(1, -1)
    
    def get_risk_level(self, prediction: int) -> str:
        """Convert prediction to risk level"""
        risk_map = {0: "Low", 1: "Medium", 2: "High"}
        return risk_map.get(prediction, "Unknown")
    
    def predict_diabetes(self, health_data: Dict) -> Tuple[str, float, list]:
        """Predict diabetes risk"""
        X = self.prepare_features(health_data, self.features['diabetes'])
        X_scaled = self.scalers['diabetes'].transform(X)
        
        prediction = self.models['diabetes'].predict(X_scaled)[0]
        probabilities = self.models['diabetes'].predict_proba(X_scaled)[0]
        
        risk_level = self.get_risk_level(prediction)
        probability = float(probabilities[prediction])
        
        # Identify risk factors
        risk_factors = []
        if health_data.get('bmi', 0) > 30:
            risk_factors.append("High BMI")
        if health_data.get('glucose', 0) > 140:
            risk_factors.append("Elevated glucose levels")
        if health_data.get('age', 0) > 45:
            risk_factors.append("Age over 45")
        if health_data.get('family_history', 0) == 1:
            risk_factors.append("Family history of diabetes")
        if health_data.get('physical_activity', 0) < 2:
            risk_factors.append("Low physical activity")
        
        return risk_level, probability, risk_factors
    
    def predict_heart_disease(self, health_data: Dict) -> Tuple[str, float, list]:
        """Predict heart disease risk"""
        X = self.prepare_features(health_data, self.features['heart_disease'])
        X_scaled = self.scalers['heart_disease'].transform(X)
        
        prediction = self.models['heart_disease'].predict(X_scaled)[0]
        probabilities = self.models['heart_disease'].predict_proba(X_scaled)[0]
        
        risk_level = self.get_risk_level(prediction)
        probability = float(probabilities[prediction])
        
        # Identify risk factors
        risk_factors = []
        if health_data.get('blood_pressure_systolic', 0) > 140:
            risk_factors.append("High blood pressure")
        if health_data.get('cholesterol', 0) > 240:
            risk_factors.append("High cholesterol")
        if health_data.get('smoking', 0) == 1:
            risk_factors.append("Smoking")
        if health_data.get('age', 0) > 55:
            risk_factors.append("Age over 55")
        if health_data.get('bmi', 0) > 30:
            risk_factors.append("Obesity")
        if health_data.get('alcohol', 0) > 7:
            risk_factors.append("High alcohol consumption")
        
        return risk_level, probability, risk_factors
    
    def predict_hypertension(self, health_data: Dict) -> Tuple[str, float, list]:
        """Predict hypertension risk"""
        X = self.prepare_features(health_data, self.features['hypertension'])
        X_scaled = self.scalers['hypertension'].transform(X)
        
        prediction = self.models['hypertension'].predict(X_scaled)[0]
        probabilities = self.models['hypertension'].predict_proba(X_scaled)[0]
        
        risk_level = self.get_risk_level(prediction)
        probability = float(probabilities[prediction])
        
        # Identify risk factors
        risk_factors = []
        if health_data.get('blood_pressure_systolic', 0) > 130:
            risk_factors.append("Elevated blood pressure")
        if health_data.get('salt_intake', 0) > 3:
            risk_factors.append("High salt intake")
        if health_data.get('bmi', 0) > 28:
            risk_factors.append("Overweight")
        if health_data.get('stress_level', 0) > 3:
            risk_factors.append("High stress levels")
        if health_data.get('family_history', 0) == 1:
            risk_factors.append("Family history of hypertension")
        if health_data.get('physical_activity', 0) < 2:
            risk_factors.append("Sedentary lifestyle")
        
        return risk_level, probability, risk_factors
    
    def predict_all(self, health_data: Dict) -> Dict:
        """Predict all health risks"""
        # Diabetes prediction
        diabetes_risk, diabetes_prob, diabetes_factors = self.predict_diabetes(health_data)
        
        # Heart disease prediction
        heart_risk, heart_prob, heart_factors = self.predict_heart_disease(health_data)
        
        # Hypertension prediction
        hypertension_risk, hypertension_prob, hypertension_factors = self.predict_hypertension(health_data)
        
        # Calculate overall risk
        risk_scores = {
            "Low": 0,
            "Medium": 1,
            "High": 2
        }
        
        avg_risk = (risk_scores[diabetes_risk] + risk_scores[heart_risk] + risk_scores[hypertension_risk]) / 3
        
        if avg_risk >= 1.5:
            overall_risk = "High"
        elif avg_risk >= 0.7:
            overall_risk = "Medium"
        else:
            overall_risk = "Low"
        
        return {
            "diabetes_risk": diabetes_risk,
            "diabetes_probability": diabetes_prob,
            "diabetes_factors": diabetes_factors,
            "heart_disease_risk": heart_risk,
            "heart_disease_probability": heart_prob,
            "heart_disease_factors": heart_factors,
            "hypertension_risk": hypertension_risk,
            "hypertension_probability": hypertension_prob,
            "hypertension_factors": hypertension_factors,
            "overall_risk": overall_risk
        }

# Global ML service instance
ml_service = None

def get_ml_service():
    """Get or create ML service instance"""
    global ml_service
    if ml_service is None:
        ml_service = MLService()
    return ml_service
