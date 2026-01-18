import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip, BarChart, Bar, XAxis, YAxis, CartesianGrid } from 'recharts';

function Dashboard() {
    const navigate = useNavigate();
    const [results, setResults] = useState(null);

    useEffect(() => {
        const storedResults = sessionStorage.getItem('latestResults');
        if (storedResults) {
            setResults(JSON.parse(storedResults));
        }
    }, []);

    if (!results) {
        return (
            <div className="text-center py-16 animate-fade-in">
                <div className="card max-w-md mx-auto">
                    <div className="text-6xl mb-4">📊</div>
                    <h2 className="text-2xl font-bold text-gray-800 mb-3">No Results Yet</h2>
                    <p className="text-gray-600 mb-6">
                        Complete a health assessment to view your personalized dashboard
                    </p>
                    <button
                        onClick={() => navigate('/')}
                        className="btn-primary"
                    >
                        Start Assessment
                    </button>
                </div>
            </div>
        );
    }

    const getRiskColor = (risk) => {
        switch (risk.toLowerCase()) {
            case 'low': return '#22c55e';
            case 'medium': return '#f59e0b';
            case 'high': return '#ef4444';
            default: return '#6b7280';
        }
    };

    const getRiskBadgeClass = (risk) => {
        switch (risk.toLowerCase()) {
            case 'low': return 'risk-badge-low';
            case 'medium': return 'risk-badge-medium';
            case 'high': return 'risk-badge-high';
            default: return 'risk-badge-low';
        }
    };

    // Prepare data for charts
    const riskData = [
        { name: 'Diabetes', value: results.recommendations[0]?.prediction_id || 0, risk: 'Medium' },
        { name: 'Heart Disease', value: results.recommendations[0]?.prediction_id || 0, risk: 'High' },
        { name: 'Hypertension', value: results.recommendations[0]?.prediction_id || 0, risk: 'Low' },
    ];

    const categoryData = results.recommendations.reduce((acc, rec) => {
        const existing = acc.find(item => item.category === rec.category);
        if (existing) {
            existing.count += 1;
        } else {
            acc.push({ category: rec.category, count: 1 });
        }
        return acc;
    }, []);

    const priorityColors = {
        High: '#ef4444',
        Medium: '#f59e0b',
        Low: '#22c55e',
    };

    return (
        <div className="animate-fade-in space-y-6">
            {/* Header */}
            <div className="text-center">
                <h1 className="text-4xl font-bold gradient-text mb-2">
                    Your Health Dashboard
                </h1>
                <p className="text-gray-600">AI-Powered Risk Assessment & Recommendations</p>
            </div>

            {/* Summary Card */}
            <div className="card bg-gradient-to-r from-primary-50 to-cyan-50 border-primary-200">
                <div className="text-center">
                    <h2 className="text-xl font-bold text-gray-800 mb-3">Health Summary</h2>
                    <p className="text-gray-700 leading-relaxed mb-4">{results.summary}</p>
                    <div className="bg-white rounded-lg p-4 border border-primary-200">
                        <p className="font-semibold text-gray-800 mb-2">Immediate Action Plan</p>
                        <p className="text-sm text-gray-700">{results.action_plan}</p>
                    </div>
                </div>
            </div>

            {/* Recommendations by Category */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {/* High Priority Recommendations */}
                <div className="card">
                    <h2 className="section-title">🚨 High Priority Actions</h2>
                    <div className="space-y-3">
                        {results.recommendations
                            .filter(rec => rec.priority === 'High')
                            .slice(0, 5)
                            .map((rec, index) => (
                                <div key={index} className="bg-danger-50 border border-danger-200 rounded-lg p-4">
                                    <div className="flex items-start justify-between mb-2">
                                        <span className="text-xs font-semibold text-danger-700 uppercase">
                                            {rec.category}
                                        </span>
                                        <span className="risk-badge-high text-xs px-2 py-1">
                                            {rec.priority}
                                        </span>
                                    </div>
                                    <p className="font-semibold text-gray-800 mb-2">{rec.recommendation}</p>
                                    <p className="text-sm text-gray-700">{rec.explanation}</p>
                                </div>
                            ))}
                        {results.recommendations.filter(rec => rec.priority === 'High').length === 0 && (
                            <p className="text-gray-500 text-center py-4">No high priority actions</p>
                        )}
                    </div>
                </div>

                {/* Recommendations by Category Chart */}
                <div className="card">
                    <h2 className="section-title">📊 Recommendations Overview</h2>
                    <ResponsiveContainer width="100%" height={250}>
                        <BarChart data={categoryData}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="category" angle={-45} textAnchor="end" height={80} />
                            <YAxis />
                            <Tooltip />
                            <Bar dataKey="count" fill="#0284c7" />
                        </BarChart>
                    </ResponsiveContainer>
                    <div className="mt-4 text-center">
                        <p className="text-sm text-gray-600">
                            Total Recommendations: <span className="font-bold text-primary-600">{results.recommendations.length}</span>
                        </p>
                    </div>
                </div>
            </div>

            {/* All Recommendations */}
            <div className="card">
                <h2 className="section-title">📋 Complete Recommendations</h2>
                <div className="space-y-4">
                    {['Diet', 'Exercise', 'Lifestyle', 'Medical', 'Warnings'].map(category => {
                        const categoryRecs = results.recommendations.filter(rec => rec.category === category);
                        if (categoryRecs.length === 0) return null;

                        return (
                            <div key={category} className="border-l-4 border-primary-500 pl-4">
                                <h3 className="font-bold text-lg text-gray-800 mb-3">{category}</h3>
                                <div className="space-y-3">
                                    {categoryRecs.map((rec, index) => (
                                        <div key={index} className="bg-gray-50 rounded-lg p-4 hover:bg-gray-100 transition-colors">
                                            <div className="flex items-start justify-between mb-2">
                                                <p className="font-semibold text-gray-800 flex-1">{rec.recommendation}</p>
                                                <span className={`${getRiskBadgeClass(rec.priority)} ml-3 text-xs px-2 py-1`}>
                                                    {rec.priority}
                                                </span>
                                            </div>
                                            <p className="text-sm text-gray-700">{rec.explanation}</p>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        );
                    })}
                </div>
            </div>

            {/* Action Buttons */}
            <div className="flex justify-center space-x-4">
                <button
                    onClick={() => navigate('/')}
                    className="btn-secondary"
                >
                    New Assessment
                </button>
                <button
                    onClick={() => window.print()}
                    className="btn-primary"
                >
                    Download Report
                </button>
            </div>
        </div>
    );
}

export default Dashboard;
