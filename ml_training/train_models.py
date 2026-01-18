"""
Machine Learning Model Training for Preventive Care Recommendation System
Trains three models: Diabetes Risk, Heart Disease Risk, and Hypertension Risk
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import joblib
import os

# Set random seed for reproducibility
np.random.seed(42)

def generate_diabetes_dataset(n_samples=1500):
    """Generate synthetic diabetes risk dataset"""
    print("Generating diabetes dataset...")
    
    data = {
        'age': np.random.randint(18, 85, n_samples),
        'bmi': np.random.normal(27, 6, n_samples),
        'glucose': np.random.normal(120, 30, n_samples),
        'blood_pressure_systolic': np.random.normal(125, 20, n_samples),
        'cholesterol': np.random.normal(200, 40, n_samples),
        'family_history': np.random.randint(0, 2, n_samples),
        'physical_activity': np.random.randint(0, 6, n_samples),  # hours per week
    }
    
    df = pd.DataFrame(data)
    
    # Create risk labels based on realistic medical criteria
    risk_score = (
        (df['age'] > 45).astype(int) * 2 +
        (df['bmi'] > 30).astype(int) * 3 +
        (df['glucose'] > 140).astype(int) * 4 +
        (df['family_history'] == 1).astype(int) * 2 +
        (df['physical_activity'] < 2).astype(int) * 1
    )
    
    # 0: Low, 1: Medium, 2: High
    df['risk_level'] = pd.cut(risk_score, bins=[-1, 3, 7, 15], labels=[0, 1, 2])
    
    return df

def generate_heart_disease_dataset(n_samples=1500):
    """Generate synthetic heart disease risk dataset"""
    print("Generating heart disease dataset...")
    
    data = {
        'age': np.random.randint(25, 85, n_samples),
        'blood_pressure_systolic': np.random.normal(130, 25, n_samples),
        'blood_pressure_diastolic': np.random.normal(85, 15, n_samples),
        'cholesterol': np.random.normal(210, 45, n_samples),
        'smoking': np.random.randint(0, 2, n_samples),
        'alcohol': np.random.randint(0, 4, n_samples),  # drinks per week
        'bmi': np.random.normal(26, 5, n_samples),
        'physical_activity': np.random.randint(0, 7, n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Create risk labels
    risk_score = (
        (df['age'] > 55).astype(int) * 2 +
        (df['blood_pressure_systolic'] > 140).astype(int) * 3 +
        (df['cholesterol'] > 240).astype(int) * 3 +
        (df['smoking'] == 1).astype(int) * 4 +
        (df['alcohol'] > 7).astype(int) * 2 +
        (df['bmi'] > 30).astype(int) * 2 +
        (df['physical_activity'] < 2).astype(int) * 1
    )
    
    df['risk_level'] = pd.cut(risk_score, bins=[-1, 4, 9, 20], labels=[0, 1, 2])
    
    return df

def generate_hypertension_dataset(n_samples=1500):
    """Generate synthetic hypertension risk dataset"""
    print("Generating hypertension dataset...")
    
    data = {
        'age': np.random.randint(20, 80, n_samples),
        'bmi': np.random.normal(27, 6, n_samples),
        'blood_pressure_systolic': np.random.normal(125, 22, n_samples),
        'blood_pressure_diastolic': np.random.normal(82, 12, n_samples),
        'salt_intake': np.random.randint(1, 5, n_samples),  # 1-4 scale
        'stress_level': np.random.randint(1, 6, n_samples),  # 1-5 scale
        'family_history': np.random.randint(0, 2, n_samples),
        'physical_activity': np.random.randint(0, 7, n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Create risk labels
    risk_score = (
        (df['age'] > 50).astype(int) * 2 +
        (df['bmi'] > 28).astype(int) * 2 +
        (df['blood_pressure_systolic'] > 130).astype(int) * 4 +
        (df['salt_intake'] > 3).astype(int) * 2 +
        (df['stress_level'] > 3).astype(int) * 1 +
        (df['family_history'] == 1).astype(int) * 2 +
        (df['physical_activity'] < 2).astype(int) * 1
    )
    
    df['risk_level'] = pd.cut(risk_score, bins=[-1, 4, 8, 16], labels=[0, 1, 2])
    
    return df

def train_model(X, y, model, model_name):
    """Train and evaluate a model"""
    print(f"\n{'='*60}")
    print(f"Training {model_name}")
    print(f"{'='*60}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model.fit(X_train_scaled, y_train)
    
    # Predictions
    y_pred = model.predict(X_test_scaled)
    
    # Evaluate
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
    recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
    
    print(f"\nModel Performance:")
    print(f"  Accuracy:  {accuracy:.4f}")
    print(f"  Precision: {precision:.4f}")
    print(f"  Recall:    {recall:.4f}")
    print(f"  F1 Score:  {f1:.4f}")
    
    print(f"\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Low', 'Medium', 'High'], zero_division=0))
    
    # Feature importance (if available)
    if hasattr(model, 'feature_importances_'):
        print(f"\nFeature Importances:")
        for feature, importance in zip(X.columns, model.feature_importances_):
            print(f"  {feature}: {importance:.4f}")
    
    return model, scaler, accuracy

def main():
    """Main training pipeline"""
    print("\n" + "="*60)
    print("PREVENTIVE CARE ML MODEL TRAINING")
    print("="*60)
    
    # Create models directory
    os.makedirs('models', exist_ok=True)
    os.makedirs('datasets', exist_ok=True)
    
    # ==================== DIABETES RISK MODEL ====================
    diabetes_df = generate_diabetes_dataset()
    diabetes_df.to_csv('datasets/diabetes_data.csv', index=False)
    
    X_diabetes = diabetes_df.drop('risk_level', axis=1)
    y_diabetes = diabetes_df['risk_level']
    
    diabetes_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        random_state=42
    )
    
    diabetes_model, diabetes_scaler, diabetes_acc = train_model(
        X_diabetes, y_diabetes, diabetes_model, "Diabetes Risk Predictor"
    )
    
    # Save model and scaler
    joblib.dump(diabetes_model, 'models/diabetes_model.pkl')
    joblib.dump(diabetes_scaler, 'models/diabetes_scaler.pkl')
    joblib.dump(X_diabetes.columns.tolist(), 'models/diabetes_features.pkl')
    print(f"\n✓ Diabetes model saved (Accuracy: {diabetes_acc:.2%})")
    
    # ==================== HEART DISEASE RISK MODEL ====================
    heart_df = generate_heart_disease_dataset()
    heart_df.to_csv('datasets/heart_disease_data.csv', index=False)
    
    X_heart = heart_df.drop('risk_level', axis=1)
    y_heart = heart_df['risk_level']
    
    heart_model = GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=5,
        random_state=42
    )
    
    heart_model, heart_scaler, heart_acc = train_model(
        X_heart, y_heart, heart_model, "Heart Disease Risk Predictor"
    )
    
    # Save model and scaler
    joblib.dump(heart_model, 'models/heart_disease_model.pkl')
    joblib.dump(heart_scaler, 'models/heart_disease_scaler.pkl')
    joblib.dump(X_heart.columns.tolist(), 'models/heart_disease_features.pkl')
    print(f"\n✓ Heart disease model saved (Accuracy: {heart_acc:.2%})")
    
    # ==================== HYPERTENSION RISK MODEL ====================
    hypertension_df = generate_hypertension_dataset()
    hypertension_df.to_csv('datasets/hypertension_data.csv', index=False)
    
    X_hypertension = hypertension_df.drop('risk_level', axis=1)
    y_hypertension = hypertension_df['risk_level']
    
    hypertension_model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        multi_class='multinomial'
    )
    
    hypertension_model, hypertension_scaler, hypertension_acc = train_model(
        X_hypertension, y_hypertension, hypertension_model, "Hypertension Risk Predictor"
    )
    
    # Save model and scaler
    joblib.dump(hypertension_model, 'models/hypertension_model.pkl')
    joblib.dump(hypertension_scaler, 'models/hypertension_scaler.pkl')
    joblib.dump(X_hypertension.columns.tolist(), 'models/hypertension_features.pkl')
    print(f"\n✓ Hypertension model saved (Accuracy: {hypertension_acc:.2%})")
    
    # ==================== SUMMARY ====================
    print("\n" + "="*60)
    print("TRAINING COMPLETE - MODEL SUMMARY")
    print("="*60)
    print(f"Diabetes Risk Model:      {diabetes_acc:.2%} accuracy")
    print(f"Heart Disease Risk Model: {heart_acc:.2%} accuracy")
    print(f"Hypertension Risk Model:  {hypertension_acc:.2%} accuracy")
    print(f"\nAll models saved to: ./models/")
    print(f"All datasets saved to: ./datasets/")
    print("="*60)

if __name__ == "__main__":
    main()
