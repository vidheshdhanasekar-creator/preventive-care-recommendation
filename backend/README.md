# Backend - Preventive Care Platform

FastAPI backend for health risk prediction and AI-powered recommendations.

## What's Inside

- **FastAPI Application** - REST API with automatic documentation
- **ML Service** - Loads and runs trained models for predictions
- **AI Agent** - Generates personalized preventive care recommendations
- **Database** - SQLite for storing predictions and history
- **Pydantic Schemas** - Request/response validation

## Setup

Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
cd app
python main.py
```

The server will start on **http://localhost:8000**

## API Documentation

Once running, visit:
- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

## Main Endpoints

- `GET /health-check` - Check if everything is running
- `POST /predict` - Get health risk predictions
- `POST /recommend` - Get AI recommendations
- `GET /history/{user_id}` - View past assessments

## Project Structure

```
app/
├── main.py           # FastAPI app and endpoints
├── database.py       # SQLite database operations
├── schemas/          # Request/response models
│   └── schemas.py
├── ml/              # Machine learning
│   └── ml_service.py
└── agents/          # AI recommendation agent
    └── care_agent.py
```

## Notes

Make sure to train the ML models first (in `ml_training/`) before starting the backend.
