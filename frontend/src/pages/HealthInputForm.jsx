import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { getRecommendations } from '../services/api';

function HealthInputForm() {
    const navigate = useNavigate();
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const [formData, setFormData] = useState({
        user_id: 'user_' + Date.now(),
        age: '',
        gender: 'Male',
        bmi: '',
        blood_pressure_systolic: '',
        blood_pressure_diastolic: '',
        glucose: '',
        cholesterol: '',
        smoking: 0,
        alcohol: '',
        physical_activity: '',
        family_history: 0,
        salt_intake: 3,
        stress_level: 3,
    });

    const handleChange = (e) => {
        const { name, value, type } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: type === 'number' ? parseFloat(value) || '' : value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(null);

        try {
            // Convert string values to numbers
            const payload = {
                ...formData,
                age: parseInt(formData.age),
                bmi: parseFloat(formData.bmi),
                blood_pressure_systolic: parseInt(formData.blood_pressure_systolic),
                blood_pressure_diastolic: parseInt(formData.blood_pressure_diastolic),
                glucose: parseFloat(formData.glucose),
                cholesterol: parseFloat(formData.cholesterol),
                smoking: parseInt(formData.smoking),
                alcohol: parseInt(formData.alcohol),
                physical_activity: parseInt(formData.physical_activity),
                family_history: parseInt(formData.family_history),
                salt_intake: parseInt(formData.salt_intake),
                stress_level: parseInt(formData.stress_level),
            };

            const response = await getRecommendations(payload);

            // Store results in sessionStorage
            sessionStorage.setItem('latestResults', JSON.stringify(response));

            // Navigate to dashboard
            navigate('/dashboard');
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to get recommendations. Please try again.');
            console.error('Error:', err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="animate-fade-in">
            <div className="text-center mb-8">
                <h1 className="text-4xl font-bold gradient-text mb-3">
                    Health Risk Assessment
                </h1>
                <p className="text-gray-600 text-lg">
                    Get personalized preventive care recommendations powered by AI
                </p>
            </div>

            <div className="card max-w-4xl mx-auto">
                <form onSubmit={handleSubmit} className="space-y-6">
                    {/* Personal Information */}
                    <div>
                        <h2 className="section-title text-xl">Personal Information</h2>
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                            <div>
                                <label className="label">Age *</label>
                                <input
                                    type="number"
                                    name="age"
                                    value={formData.age}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="18"
                                    max="120"
                                    placeholder="e.g., 45"
                                />
                            </div>

                            <div>
                                <label className="label">Gender *</label>
                                <select
                                    name="gender"
                                    value={formData.gender}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                >
                                    <option value="Male">Male</option>
                                    <option value="Female">Female</option>
                                    <option value="Other">Other</option>
                                </select>
                            </div>

                            <div>
                                <label className="label">BMI *</label>
                                <input
                                    type="number"
                                    name="bmi"
                                    value={formData.bmi}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="10"
                                    max="60"
                                    step="0.1"
                                    placeholder="e.g., 28.5"
                                />
                            </div>
                        </div>
                    </div>

                    {/* Vital Signs */}
                    <div>
                        <h2 className="section-title text-xl">Vital Signs</h2>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label className="label">Systolic Blood Pressure (mmHg) *</label>
                                <input
                                    type="number"
                                    name="blood_pressure_systolic"
                                    value={formData.blood_pressure_systolic}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="70"
                                    max="250"
                                    placeholder="e.g., 135"
                                />
                            </div>

                            <div>
                                <label className="label">Diastolic Blood Pressure (mmHg) *</label>
                                <input
                                    type="number"
                                    name="blood_pressure_diastolic"
                                    value={formData.blood_pressure_diastolic}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="40"
                                    max="150"
                                    placeholder="e.g., 88"
                                />
                            </div>

                            <div>
                                <label className="label">Blood Glucose (mg/dL) *</label>
                                <input
                                    type="number"
                                    name="glucose"
                                    value={formData.glucose}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="50"
                                    max="400"
                                    step="0.1"
                                    placeholder="e.g., 125"
                                />
                            </div>

                            <div>
                                <label className="label">Cholesterol (mg/dL) *</label>
                                <input
                                    type="number"
                                    name="cholesterol"
                                    value={formData.cholesterol}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="100"
                                    max="400"
                                    step="0.1"
                                    placeholder="e.g., 220"
                                />
                            </div>
                        </div>
                    </div>

                    {/* Lifestyle Factors */}
                    <div>
                        <h2 className="section-title text-xl">Lifestyle Factors</h2>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label className="label">Smoking Status *</label>
                                <select
                                    name="smoking"
                                    value={formData.smoking}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                >
                                    <option value="0">Non-smoker</option>
                                    <option value="1">Smoker</option>
                                </select>
                            </div>

                            <div>
                                <label className="label">Alcohol (drinks/week) *</label>
                                <input
                                    type="number"
                                    name="alcohol"
                                    value={formData.alcohol}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="0"
                                    max="10"
                                    placeholder="e.g., 2"
                                />
                            </div>

                            <div>
                                <label className="label">Physical Activity (hours/week) *</label>
                                <input
                                    type="number"
                                    name="physical_activity"
                                    value={formData.physical_activity}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                    min="0"
                                    max="7"
                                    placeholder="e.g., 3"
                                />
                            </div>

                            <div>
                                <label className="label">Family History of Diseases *</label>
                                <select
                                    name="family_history"
                                    value={formData.family_history}
                                    onChange={handleChange}
                                    className="input-field"
                                    required
                                >
                                    <option value="0">No</option>
                                    <option value="1">Yes</option>
                                </select>
                            </div>

                            <div>
                                <label className="label">Salt Intake (1-5 scale) *</label>
                                <input
                                    type="range"
                                    name="salt_intake"
                                    value={formData.salt_intake}
                                    onChange={handleChange}
                                    className="w-full"
                                    min="1"
                                    max="5"
                                />
                                <div className="flex justify-between text-xs text-gray-600 mt-1">
                                    <span>Low (1)</span>
                                    <span className="font-semibold text-primary-600">{formData.salt_intake}</span>
                                    <span>High (5)</span>
                                </div>
                            </div>

                            <div>
                                <label className="label">Stress Level (1-5 scale) *</label>
                                <input
                                    type="range"
                                    name="stress_level"
                                    value={formData.stress_level}
                                    onChange={handleChange}
                                    className="w-full"
                                    min="1"
                                    max="5"
                                />
                                <div className="flex justify-between text-xs text-gray-600 mt-1">
                                    <span>Low (1)</span>
                                    <span className="font-semibold text-primary-600">{formData.stress_level}</span>
                                    <span>High (5)</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    {/* Error Message */}
                    {error && (
                        <div className="bg-danger-50 border border-danger-200 text-danger-700 px-4 py-3 rounded-lg">
                            <p className="font-semibold">Error</p>
                            <p className="text-sm">{error}</p>
                        </div>
                    )}

                    {/* Submit Button */}
                    <div className="flex justify-center pt-4">
                        <button
                            type="submit"
                            disabled={loading}
                            className="btn-primary px-12 py-4 text-lg disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            {loading ? (
                                <span className="flex items-center">
                                    <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                                        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                                        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                    </svg>
                                    Analyzing...
                                </span>
                            ) : (
                                'Get AI Recommendations'
                            )}
                        </button>
                    </div>
                </form>
            </div>

            {/* Info Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8 max-w-4xl mx-auto">
                <div className="card text-center">
                    <div className="text-3xl mb-2">🧬</div>
                    <h3 className="font-semibold text-gray-800 mb-1">ML Prediction</h3>
                    <p className="text-sm text-gray-600">Advanced machine learning models analyze your health data</p>
                </div>
                <div className="card text-center">
                    <div className="text-3xl mb-2">🤖</div>
                    <h3 className="font-semibold text-gray-800 mb-1">AI Agent</h3>
                    <p className="text-sm text-gray-600">Intelligent agent generates personalized recommendations</p>
                </div>
                <div className="card text-center">
                    <div className="text-3xl mb-2">📊</div>
                    <h3 className="font-semibold text-gray-800 mb-1">Explainable AI</h3>
                    <p className="text-sm text-gray-600">Clear explanations for every recommendation</p>
                </div>
            </div>
        </div>
    );
}

export default HealthInputForm;
