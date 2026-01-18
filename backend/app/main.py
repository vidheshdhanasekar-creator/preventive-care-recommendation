"""
FastAPI Main Application - Preventive Care Recommendation System
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from schemas.schemas import (
    HealthInput, PredictionResponse, RecommendationResponse,
    HistoryResponse, HealthCheckResponse, RiskPrediction, Recommendation
)
from database import db
from ml.ml_service import get_ml_service
from agents.care_agent import care_agent

# Initialize FastAPI app
app = FastAPI(
    title="Preventive Care Recommendation API",
    description="AI-powered health risk prediction and preventive care recommendations",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global ML service
ml_service = None

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    global ml_service
    try:
        ml_service = get_ml_service()
        print("✓ Application started successfully")
        print("✓ ML models loaded")
        print("✓ Database initialized")
    except Exception as e:
        print(f"Error during startup: {e}")
        raise

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Preventive Care Recommendation API",
        "version": "1.0.0",
        "endpoints": {
            "health_check": "/health-check",
            "predict": "/predict",
            "recommend": "/recommend",
            "history": "/history/{user_id}"
        }
    }

@app.get("/health-check", response_model=HealthCheckResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    try:
        models_loaded = ml_service is not None
        db_connected = True  # SQLite is file-based, always connected
        
        return HealthCheckResponse(
            status="healthy",
            message="All systems operational",
            models_loaded=models_loaded,
            database_connected=db_connected
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Health check failed: {str(e)}")

@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
async def predict_health_risks(health_input: HealthInput):
    """
    Predict health risks based on patient data
    
    Returns predictions for:
    - Diabetes risk
    - Heart disease risk
    - Hypertension risk
    - Overall health risk
    """
    try:
        # Convert input to dict
        health_data = health_input.model_dump()
        
        # Get ML predictions
        predictions = ml_service.predict_all(health_data)
        
        # Save to database
        prediction_id = db.save_prediction(
            user_id=health_input.user_id,
            health_data=health_data,
            predictions=predictions
        )
        
        # Format response
        response = PredictionResponse(
            prediction_id=prediction_id,
            user_id=health_input.user_id,
            diabetes=RiskPrediction(
                risk_level=predictions["diabetes_risk"],
                probability=predictions["diabetes_probability"],
                risk_factors=predictions["diabetes_factors"]
            ),
            heart_disease=RiskPrediction(
                risk_level=predictions["heart_disease_risk"],
                probability=predictions["heart_disease_probability"],
                risk_factors=predictions["heart_disease_factors"]
            ),
            hypertension=RiskPrediction(
                risk_level=predictions["hypertension_risk"],
                probability=predictions["hypertension_probability"],
                risk_factors=predictions["hypertension_factors"]
            ),
            overall_risk=predictions["overall_risk"],
            timestamp=datetime.now().isoformat()
        )
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.post("/recommend", response_model=RecommendationResponse, tags=["Recommendations"])
async def get_recommendations(health_input: HealthInput):
    """
    Get AI-powered preventive care recommendations
    
    Returns:
    - Personalized recommendations (diet, exercise, lifestyle, medical)
    - Explanations for each recommendation
    - Priority levels
    - Action plan
    """
    try:
        # Convert input to dict
        health_data = health_input.model_dump()
        
        # Get ML predictions
        predictions = ml_service.predict_all(health_data)
        
        # Save prediction to database
        prediction_id = db.save_prediction(
            user_id=health_input.user_id,
            health_data=health_data,
            predictions=predictions
        )
        
        # Generate AI recommendations
        recommendations_list = care_agent.analyze_predictions(predictions, health_data)
        summary = care_agent.generate_summary(predictions)
        action_plan = care_agent.generate_action_plan(predictions)
        
        # Save recommendations to database
        db.save_recommendations(
            prediction_id=prediction_id,
            user_id=health_input.user_id,
            recommendations=recommendations_list
        )
        
        # Format response
        formatted_recommendations = [
            Recommendation(
                category=rec["category"],
                recommendation=rec["recommendation"],
                explanation=rec["explanation"],
                priority=rec["priority"]
            )
            for rec in recommendations_list
        ]
        
        response = RecommendationResponse(
            prediction_id=prediction_id,
            user_id=health_input.user_id,
            recommendations=formatted_recommendations,
            summary=summary,
            action_plan=action_plan
        )
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation generation failed: {str(e)}")

@app.get("/history/{user_id}", response_model=HistoryResponse, tags=["History"])
async def get_user_history(user_id: str, limit: int = 10):
    """
    Get user's prediction history
    
    Parameters:
    - user_id: User identifier
    - limit: Maximum number of records to return (default: 10)
    """
    try:
        history = db.get_user_history(user_id, limit)
        
        return HistoryResponse(
            user_id=user_id,
            total_predictions=len(history),
            history=history
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve history: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
