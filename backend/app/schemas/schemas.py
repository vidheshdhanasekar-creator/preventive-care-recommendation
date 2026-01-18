"""
Pydantic schemas for request/response validation
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class HealthInput(BaseModel):
    """Patient health input data"""
    user_id: str = Field(..., description="Unique user identifier")
    age: int = Field(..., ge=18, le=120, description="Age in years")
    gender: str = Field(..., description="Gender (Male/Female/Other)")
    bmi: float = Field(..., ge=10, le=60, description="Body Mass Index")
    blood_pressure_systolic: int = Field(..., ge=70, le=250, description="Systolic BP (mmHg)")
    blood_pressure_diastolic: int = Field(..., ge=40, le=150, description="Diastolic BP (mmHg)")
    glucose: float = Field(..., ge=50, le=400, description="Blood glucose level (mg/dL)")
    cholesterol: float = Field(..., ge=100, le=400, description="Cholesterol level (mg/dL)")
    smoking: int = Field(..., ge=0, le=1, description="Smoking status (0=No, 1=Yes)")
    alcohol: int = Field(..., ge=0, le=10, description="Alcohol drinks per week")
    physical_activity: int = Field(..., ge=0, le=7, description="Exercise hours per week")
    family_history: int = Field(..., ge=0, le=1, description="Family history of diseases (0=No, 1=Yes)")
    salt_intake: int = Field(..., ge=1, le=5, description="Salt intake level (1-5 scale)")
    stress_level: int = Field(..., ge=1, le=5, description="Stress level (1-5 scale)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user123",
                "age": 45,
                "gender": "Male",
                "bmi": 28.5,
                "blood_pressure_systolic": 135,
                "blood_pressure_diastolic": 88,
                "glucose": 125,
                "cholesterol": 220,
                "smoking": 0,
                "alcohol": 2,
                "physical_activity": 3,
                "family_history": 1,
                "salt_intake": 3,
                "stress_level": 4
            }
        }

class RiskPrediction(BaseModel):
    """Individual risk prediction"""
    risk_level: str = Field(..., description="Risk level: Low, Medium, or High")
    probability: float = Field(..., ge=0, le=1, description="Probability score")
    risk_factors: List[str] = Field(default_factory=list, description="Identified risk factors")

class PredictionResponse(BaseModel):
    """ML prediction response"""
    prediction_id: int = Field(..., description="Unique prediction ID")
    user_id: str
    diabetes: RiskPrediction
    heart_disease: RiskPrediction
    hypertension: RiskPrediction
    overall_risk: str = Field(..., description="Overall health risk assessment")
    timestamp: str = Field(..., description="Prediction timestamp")

class Recommendation(BaseModel):
    """Single recommendation"""
    category: str = Field(..., description="Category: Diet, Exercise, Lifestyle, Medical, Warning")
    recommendation: str = Field(..., description="Specific recommendation")
    explanation: str = Field(..., description="Why this recommendation is important")
    priority: str = Field(..., description="Priority: High, Medium, Low")

class RecommendationResponse(BaseModel):
    """AI agent recommendation response"""
    prediction_id: int
    user_id: str
    recommendations: List[Recommendation]
    summary: str = Field(..., description="Overall health summary")
    action_plan: str = Field(..., description="Immediate action plan")

class HistoryItem(BaseModel):
    """Single history entry"""
    prediction_id: int
    age: int
    gender: str
    bmi: float
    diabetes_risk: str
    heart_disease_risk: str
    hypertension_risk: str
    overall_risk: str
    created_at: str

class HistoryResponse(BaseModel):
    """User history response"""
    user_id: str
    total_predictions: int
    history: List[HistoryItem]

class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    message: str
    models_loaded: bool
    database_connected: bool
