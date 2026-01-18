"""
AI Agent for Preventive Care Recommendations
Rule-based reasoning engine with explainable outputs
"""

from typing import Dict, List

class PreventiveCareAgent:
    """AI Agent for generating personalized preventive care recommendations"""
    
    def __init__(self):
        self.recommendation_rules = self._initialize_rules()
    
    def _initialize_rules(self) -> Dict:
        """Initialize recommendation rules database"""
        return {
            "diabetes": {
                "High": {
                    "diet": [
                        "Adopt a low-glycemic index diet with whole grains, vegetables, and lean proteins",
                        "Limit refined sugars and processed carbohydrates",
                        "Include fiber-rich foods (30-35g daily)",
                        "Monitor portion sizes and meal timing"
                    ],
                    "exercise": [
                        "Engage in 150 minutes of moderate aerobic activity weekly",
                        "Include resistance training 2-3 times per week",
                        "Take short walks after meals to regulate blood sugar"
                    ],
                    "lifestyle": [
                        "Monitor blood glucose levels regularly",
                        "Maintain a healthy weight (target BMI 18.5-24.9)",
                        "Get 7-8 hours of quality sleep",
                        "Manage stress through meditation or yoga"
                    ],
                    "medical": [
                        "Schedule HbA1c test every 3 months",
                        "Consult endocrinologist for comprehensive evaluation",
                        "Get annual eye and foot examinations",
                        "Consider diabetes prevention program"
                    ],
                    "warnings": [
                        "⚠️ HIGH RISK: Immediate medical consultation recommended",
                        "Monitor for symptoms: excessive thirst, frequent urination, fatigue"
                    ]
                },
                "Medium": {
                    "diet": [
                        "Reduce sugar intake and choose complex carbohydrates",
                        "Increase vegetable and fruit consumption",
                        "Limit processed foods"
                    ],
                    "exercise": [
                        "Aim for 30 minutes of moderate activity 5 days per week",
                        "Include strength training exercises"
                    ],
                    "lifestyle": [
                        "Work towards healthy weight if overweight",
                        "Reduce sedentary time"
                    ],
                    "medical": [
                        "Get fasting glucose test annually",
                        "Discuss prevention strategies with your doctor"
                    ],
                    "warnings": []
                },
                "Low": {
                    "diet": ["Maintain balanced diet with whole foods"],
                    "exercise": ["Continue regular physical activity"],
                    "lifestyle": ["Maintain healthy lifestyle habits"],
                    "medical": ["Routine health checkups every 1-2 years"],
                    "warnings": []
                }
            },
            "heart_disease": {
                "High": {
                    "diet": [
                        "Follow DASH or Mediterranean diet",
                        "Limit saturated fats to <7% of daily calories",
                        "Reduce sodium intake to <1500mg daily",
                        "Increase omega-3 fatty acids (fish, nuts, seeds)",
                        "Eliminate trans fats completely"
                    ],
                    "exercise": [
                        "Cardiac rehabilitation program recommended",
                        "Start with low-intensity activities, gradually increase",
                        "Aim for 150 minutes moderate aerobic activity weekly"
                    ],
                    "lifestyle": [
                        "QUIT SMOKING immediately if applicable",
                        "Limit alcohol to 1 drink/day (women) or 2 drinks/day (men)",
                        "Manage stress through relaxation techniques",
                        "Maintain healthy weight"
                    ],
                    "medical": [
                        "Comprehensive cardiac evaluation urgently needed",
                        "Lipid panel and cardiac biomarkers testing",
                        "Blood pressure monitoring twice daily",
                        "Consider statin therapy (consult cardiologist)",
                        "ECG and stress test recommended"
                    ],
                    "warnings": [
                        "🚨 CRITICAL: Seek immediate medical attention",
                        "Watch for: chest pain, shortness of breath, irregular heartbeat",
                        "Keep emergency contacts readily available"
                    ]
                },
                "Medium": {
                    "diet": [
                        "Reduce cholesterol and saturated fat intake",
                        "Increase fruits, vegetables, and whole grains",
                        "Limit sodium to <2300mg daily"
                    ],
                    "exercise": [
                        "Regular cardiovascular exercise 4-5 times weekly",
                        "Include walking, swimming, or cycling"
                    ],
                    "lifestyle": [
                        "Reduce smoking or quit completely",
                        "Moderate alcohol consumption",
                        "Stress management practices"
                    ],
                    "medical": [
                        "Annual cardiac risk assessment",
                        "Blood pressure and cholesterol monitoring",
                        "Consult doctor about preventive medications"
                    ],
                    "warnings": []
                },
                "Low": {
                    "diet": ["Heart-healthy diet with fruits and vegetables"],
                    "exercise": ["Maintain regular physical activity"],
                    "lifestyle": ["Continue healthy habits"],
                    "medical": ["Routine checkups every 1-2 years"],
                    "warnings": []
                }
            },
            "hypertension": {
                "High": {
                    "diet": [
                        "Strict DASH diet implementation",
                        "Sodium restriction to <1500mg daily",
                        "Increase potassium-rich foods (bananas, spinach, sweet potatoes)",
                        "Limit caffeine intake",
                        "Reduce alcohol consumption"
                    ],
                    "exercise": [
                        "Regular aerobic exercise 5-7 days per week",
                        "Include activities like brisk walking, cycling, swimming",
                        "Avoid heavy weightlifting initially"
                    ],
                    "lifestyle": [
                        "Daily blood pressure monitoring (morning and evening)",
                        "Weight loss if overweight (even 5-10 lbs helps)",
                        "Stress reduction techniques (meditation, deep breathing)",
                        "Ensure adequate sleep (7-9 hours)"
                    ],
                    "medical": [
                        "Immediate consultation with healthcare provider",
                        "May require antihypertensive medication",
                        "Regular BP monitoring and follow-ups",
                        "Kidney function and electrolyte testing",
                        "Assess for secondary causes of hypertension"
                    ],
                    "warnings": [
                        "⚠️ URGENT: Blood pressure requires immediate medical attention",
                        "Monitor for: severe headaches, vision changes, chest pain"
                    ]
                },
                "Medium": {
                    "diet": [
                        "Reduce sodium intake to <2300mg daily",
                        "Increase fruits and vegetables",
                        "Limit processed foods"
                    ],
                    "exercise": [
                        "Regular physical activity 30 minutes daily",
                        "Include aerobic exercises"
                    ],
                    "lifestyle": [
                        "Monitor blood pressure weekly",
                        "Reduce stress levels",
                        "Maintain healthy weight"
                    ],
                    "medical": [
                        "Blood pressure checks every 3-6 months",
                        "Discuss lifestyle modifications with doctor"
                    ],
                    "warnings": []
                },
                "Low": {
                    "diet": ["Balanced diet with limited sodium"],
                    "exercise": ["Regular physical activity"],
                    "lifestyle": ["Maintain healthy habits"],
                    "medical": ["Annual blood pressure screening"],
                    "warnings": []
                }
            }
        }
    
    def analyze_predictions(self, predictions: Dict, health_data: Dict) -> List[Dict]:
        """Analyze ML predictions and generate recommendations"""
        recommendations = []
        
        # Process each condition
        conditions = [
            ("diabetes", predictions["diabetes_risk"], predictions["diabetes_factors"]),
            ("heart_disease", predictions["heart_disease_risk"], predictions["heart_disease_factors"]),
            ("hypertension", predictions["hypertension_risk"], predictions["hypertension_factors"])
        ]
        
        for condition, risk_level, risk_factors in conditions:
            if condition in self.recommendation_rules and risk_level in self.recommendation_rules[condition]:
                rules = self.recommendation_rules[condition][risk_level]
                
                # Generate recommendations for each category
                for category in ["diet", "exercise", "lifestyle", "medical", "warnings"]:
                    if category in rules and rules[category]:
                        for rec in rules[category]:
                            priority = self._calculate_priority(risk_level, category)
                            explanation = self._generate_explanation(condition, risk_level, category, risk_factors)
                            
                            recommendations.append({
                                "category": category.capitalize(),
                                "recommendation": rec,
                                "explanation": explanation,
                                "priority": priority,
                                "condition": condition
                            })
        
        # Sort by priority
        priority_order = {"High": 0, "Medium": 1, "Low": 2}
        recommendations.sort(key=lambda x: priority_order[x["priority"]])
        
        return recommendations
    
    def _calculate_priority(self, risk_level: str, category: str) -> str:
        """Calculate recommendation priority"""
        if risk_level == "High":
            if category in ["warnings", "medical"]:
                return "High"
            else:
                return "Medium"
        elif risk_level == "Medium":
            if category == "medical":
                return "Medium"
            else:
                return "Low"
        else:
            return "Low"
    
    def _generate_explanation(self, condition: str, risk_level: str, category: str, risk_factors: List[str]) -> str:
        """Generate explanation for recommendation"""
        condition_names = {
            "diabetes": "diabetes",
            "heart_disease": "heart disease",
            "hypertension": "hypertension"
        }
        
        condition_name = condition_names.get(condition, condition)
        
        if risk_level == "High":
            base = f"Your {risk_level.lower()} risk for {condition_name} requires immediate attention. "
        elif risk_level == "Medium":
            base = f"Your {risk_level.lower()} risk for {condition_name} can be reduced with lifestyle changes. "
        else:
            base = f"Maintain your healthy habits to keep {condition_name} risk low. "
        
        if risk_factors:
            factors_text = ", ".join(risk_factors[:3])
            base += f"Key factors: {factors_text}. "
        
        benefit_map = {
            "diet": "Proper nutrition helps regulate blood sugar, cholesterol, and blood pressure.",
            "exercise": "Regular physical activity strengthens your cardiovascular system and improves metabolic health.",
            "lifestyle": "Healthy lifestyle choices reduce disease progression and improve overall wellbeing.",
            "medical": "Regular medical monitoring enables early detection and intervention.",
            "warnings": "Early recognition of symptoms can prevent serious complications."
        }
        
        base += benefit_map.get(category, "")
        
        return base
    
    def generate_summary(self, predictions: Dict) -> str:
        """Generate overall health summary"""
        overall_risk = predictions["overall_risk"]
        
        risks = []
        if predictions["diabetes_risk"] != "Low":
            risks.append(f"diabetes ({predictions['diabetes_risk'].lower()} risk)")
        if predictions["heart_disease_risk"] != "Low":
            risks.append(f"heart disease ({predictions['heart_disease_risk'].lower()} risk)")
        if predictions["hypertension_risk"] != "Low":
            risks.append(f"hypertension ({predictions['hypertension_risk'].lower()} risk)")
        
        if overall_risk == "High":
            summary = "⚠️ Your health assessment indicates HIGH RISK for multiple conditions. "
        elif overall_risk == "Medium":
            summary = "Your health assessment shows MODERATE RISK that can be improved. "
        else:
            summary = "✓ Your health assessment shows LOW RISK. Continue your healthy habits. "
        
        if risks:
            summary += f"Areas of concern: {', '.join(risks)}. "
        
        return summary
    
    def generate_action_plan(self, predictions: Dict) -> str:
        """Generate immediate action plan"""
        overall_risk = predictions["overall_risk"]
        
        if overall_risk == "High":
            return ("IMMEDIATE ACTIONS: 1) Schedule urgent medical consultation within 48 hours. "
                   "2) Begin blood pressure and glucose monitoring. "
                   "3) Start implementing dietary changes immediately. "
                   "4) Avoid strenuous activities until medical clearance.")
        elif overall_risk == "Medium":
            return ("RECOMMENDED ACTIONS: 1) Schedule medical checkup within 2 weeks. "
                   "2) Begin gradual lifestyle modifications. "
                   "3) Start tracking health metrics. "
                   "4) Implement dietary and exercise recommendations.")
        else:
            return ("MAINTENANCE PLAN: 1) Continue current healthy habits. "
                   "2) Schedule routine checkup annually. "
                   "3) Stay active and maintain balanced diet. "
                   "4) Monitor health metrics periodically.")

# Global agent instance
care_agent = PreventiveCareAgent()
