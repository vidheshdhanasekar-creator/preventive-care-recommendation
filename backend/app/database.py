"""
Database configuration and models for Preventive Care Recommendation System
"""

import sqlite3
from datetime import datetime
import json
from typing import Optional, List, Dict

class Database:
    def __init__(self, db_path: str = "preventive_care.db"):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                name TEXT,
                email TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Predictions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                age INTEGER,
                gender TEXT,
                bmi REAL,
                blood_pressure_systolic INTEGER,
                blood_pressure_diastolic INTEGER,
                glucose REAL,
                cholesterol REAL,
                smoking INTEGER,
                alcohol INTEGER,
                physical_activity INTEGER,
                family_history INTEGER,
                salt_intake INTEGER,
                stress_level INTEGER,
                diabetes_risk TEXT,
                diabetes_probability REAL,
                heart_disease_risk TEXT,
                heart_disease_probability REAL,
                hypertension_risk TEXT,
                hypertension_probability REAL,
                overall_risk TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        
        # Recommendations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recommendations (
                recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                prediction_id INTEGER,
                user_id TEXT,
                category TEXT,
                recommendation TEXT,
                explanation TEXT,
                priority TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (prediction_id) REFERENCES predictions(prediction_id),
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        
        conn.commit()
        conn.close()
    
    def create_user(self, user_id: str, name: str, email: str):
        """Create or update user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT OR REPLACE INTO users (user_id, name, email)
            VALUES (?, ?, ?)
        """, (user_id, name, email))
        
        conn.commit()
        conn.close()
    
    def save_prediction(self, user_id: str, health_data: dict, predictions: dict) -> int:
        """Save prediction to database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO predictions (
                user_id, age, gender, bmi, blood_pressure_systolic, blood_pressure_diastolic,
                glucose, cholesterol, smoking, alcohol, physical_activity, family_history,
                salt_intake, stress_level, diabetes_risk, diabetes_probability,
                heart_disease_risk, heart_disease_probability, hypertension_risk,
                hypertension_probability, overall_risk
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            health_data.get('age'),
            health_data.get('gender'),
            health_data.get('bmi'),
            health_data.get('blood_pressure_systolic'),
            health_data.get('blood_pressure_diastolic'),
            health_data.get('glucose'),
            health_data.get('cholesterol'),
            health_data.get('smoking'),
            health_data.get('alcohol'),
            health_data.get('physical_activity'),
            health_data.get('family_history'),
            health_data.get('salt_intake'),
            health_data.get('stress_level'),
            predictions.get('diabetes_risk'),
            predictions.get('diabetes_probability'),
            predictions.get('heart_disease_risk'),
            predictions.get('heart_disease_probability'),
            predictions.get('hypertension_risk'),
            predictions.get('hypertension_probability'),
            predictions.get('overall_risk')
        ))
        
        prediction_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return prediction_id
    
    def save_recommendations(self, prediction_id: int, user_id: str, recommendations: List[Dict]):
        """Save recommendations to database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        for rec in recommendations:
            cursor.execute("""
                INSERT INTO recommendations (
                    prediction_id, user_id, category, recommendation, explanation, priority
                ) VALUES (?, ?, ?, ?, ?, ?)
            """, (
                prediction_id,
                user_id,
                rec.get('category'),
                rec.get('recommendation'),
                rec.get('explanation'),
                rec.get('priority')
            ))
        
        conn.commit()
        conn.close()
    
    def get_user_history(self, user_id: str, limit: int = 10) -> List[Dict]:
        """Get user's prediction history"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM predictions
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT ?
        """, (user_id, limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        history = []
        for row in rows:
            history.append({
                'prediction_id': row['prediction_id'],
                'age': row['age'],
                'gender': row['gender'],
                'bmi': row['bmi'],
                'diabetes_risk': row['diabetes_risk'],
                'heart_disease_risk': row['heart_disease_risk'],
                'hypertension_risk': row['hypertension_risk'],
                'overall_risk': row['overall_risk'],
                'created_at': row['created_at']
            })
        
        return history
    
    def get_prediction_recommendations(self, prediction_id: int) -> List[Dict]:
        """Get recommendations for a specific prediction"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM recommendations
            WHERE prediction_id = ?
            ORDER BY priority DESC
        """, (prediction_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        recommendations = []
        for row in rows:
            recommendations.append({
                'category': row['category'],
                'recommendation': row['recommendation'],
                'explanation': row['explanation'],
                'priority': row['priority']
            })
        
        return recommendations

# Global database instance
db = Database()
