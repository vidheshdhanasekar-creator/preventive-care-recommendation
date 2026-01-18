# Preventive Care Recommendation Platform

A comprehensive healthcare AI platform that combines machine learning risk prediction with intelligent preventive care recommendations. This project demonstrates full-stack development skills, ML integration, and AI agent design for a CTS placement interview.

## What This Project Does

This platform helps assess health risks and provides personalized preventive care recommendations:

- **Predicts health risks** for diabetes, heart disease, and hypertension using machine learning
- **Generates AI-powered recommendations** for diet, exercise, lifestyle changes, and medical checkups
- **Explains the reasoning** behind each recommendation for transparency
- **Tracks assessment history** to monitor health trends over time

## Technology Stack

### Frontend
- **React 18** - Modern UI library
- **Vite** - Fast build tool and dev server
- **Tailwind CSS** - Utility-first styling
- **Recharts** - Data visualization
- **Axios** - API communication

### Backend
- **FastAPI** - High-performance Python web framework
- **Pydantic** - Data validation
- **SQLite** - Lightweight database
- **Uvicorn** - ASGI server

### Machine Learning
- **Scikit-learn** - ML algorithms (Random Forest, Gradient Boosting, Logistic Regression)
- **Pandas & NumPy** - Data processing
- **Joblib** - Model persistence

## Project Structure

```
preventive_care_recommmendation/
├── frontend/              # React application
│   ├── src/
│   │   ├── pages/        # Main pages (Form, Dashboard, History)
│   │   └── services/     # API integration
│   └── package.json
│
├── backend/              # FastAPI application
│   ├── app/
│   │   ├── main.py      # API endpoints
│   │   ├── database.py  # SQLite operations
│   │   ├── ml/          # ML prediction service
│   │   ├── agents/      # AI recommendation agent
│   │   └── schemas/     # Data validation
│   └── requirements.txt
│
└── ml_training/          # Model training
    ├── train_models.py  # Training script
    ├── datasets/        # Generated data
    └── models/          # Trained models
```

## Getting Started

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm

### Step 1: Train the ML Models

First, we need to train the machine learning models:

```bash
cd ml_training
pip install scikit-learn pandas numpy joblib
python train_models.py
```

You should see output showing the training progress and final accuracy scores (typically >85% for all models).

### Step 2: Start the Backend

```bash
cd backend
pip install -r requirements.txt
cd app
python main.py
```

The backend will start on **http://localhost:8000**. You can view the API documentation at **http://localhost:8000/docs**.

### Step 3: Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend will start on **http://localhost:3000**. Open this URL in your browser to use the application.

## How to Use

1. **Fill out the health assessment form** with patient information (age, BMI, blood pressure, etc.)
2. **Submit the form** to get ML predictions and AI recommendations
3. **View the dashboard** showing risk levels, recommendations, and action plans
4. **Check the history page** to see past assessments

### Sample Test Data

Try this high-risk patient profile to see the full capabilities:

- Age: 52
- Gender: Female
- BMI: 31.2
- Systolic BP: 145
- Diastolic BP: 92
- Glucose: 148
- Cholesterol: 245
- Smoking: No
- Alcohol: 1 drink/week
- Physical Activity: 2 hours/week
- Family History: Yes
- Salt Intake: 4 (High)
- Stress Level: 4 (High)

## API Endpoints

The backend provides four main endpoints:

### Health Check
```
GET /health-check
```
Returns system status and confirms all services are running.

### Predict Health Risks
```
POST /predict
```
Accepts patient health data and returns risk predictions for diabetes, heart disease, and hypertension.

### Get Recommendations
```
POST /recommend
```
Returns AI-generated preventive care recommendations based on health data.

### Get User History
```
GET /history/{user_id}
```
Retrieves past assessment history for a specific user.

## Machine Learning Models

The platform uses three specialized models:

### Diabetes Risk Predictor
- **Algorithm**: Random Forest Classifier
- **Features**: Age, BMI, glucose levels, blood pressure, family history, physical activity
- **Accuracy**: ~99%

### Heart Disease Risk Predictor
- **Algorithm**: Gradient Boosting Classifier
- **Features**: Age, blood pressure, cholesterol, smoking status, alcohol consumption, BMI, physical activity
- **Accuracy**: ~98%

### Hypertension Risk Predictor
- **Algorithm**: Logistic Regression
- **Features**: Age, BMI, blood pressure, salt intake, stress level, family history, physical activity
- **Accuracy**: ~75%

## AI Agent System

The recommendation agent uses a rule-based reasoning engine with over 100 medical recommendations organized by:

- **Condition type** (diabetes, heart disease, hypertension)
- **Risk level** (low, medium, high)
- **Category** (diet, exercise, lifestyle, medical, warnings)

Each recommendation includes:
- **Clear action items** - Specific steps to take
- **Explanations** - Why this recommendation matters
- **Risk factors** - What triggered this recommendation
- **Priority levels** - Which actions are most urgent

## Key Features

✅ **Full-stack architecture** - Complete React + FastAPI integration  
✅ **Machine learning** - Three trained models with high accuracy  
✅ **Explainable AI** - Clear reasoning for every recommendation  
✅ **Professional UI** - Healthcare-focused design with charts  
✅ **Database persistence** - Track assessment history  
✅ **API documentation** - Auto-generated with FastAPI  

## Interview Talking Points

This project demonstrates:

1. **Full-stack development** - React frontend communicating with FastAPI backend
2. **ML pipeline** - Data generation, training, evaluation, and deployment
3. **AI agent design** - Rule-based reasoning with explainable outputs
4. **Software architecture** - Modular, scalable, production-ready structure
5. **Database design** - Normalized schema for efficient data storage
6. **API design** - RESTful endpoints with proper validation
7. **UI/UX design** - Professional healthcare interface with data visualization

## Future Enhancements

- User authentication and authorization
- Integration with real medical datasets
- LLM integration for natural language recommendations
- PDF report generation
- Email notifications for high-risk assessments
- Mobile app version
- Advanced analytics dashboard
- Integration with wearable devices

## Notes

This is a demonstration project built for technical interview purposes. For production use with real patients, you would need to:
- Integrate with validated medical datasets
- Get recommendations reviewed by healthcare professionals
- Implement proper security and HIPAA compliance
- Add comprehensive testing and monitoring
- Obtain necessary medical certifications

---

**Built for CTS Placement Interview**  
Demonstrating full-stack development, ML integration, and AI agent design skills.
