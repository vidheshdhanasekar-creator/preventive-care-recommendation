import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getUserHistory } from '../services/api';

function History() {
    const navigate = useNavigate();
    const [history, setHistory] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [userId] = useState('user_' + Date.now()); // In production, get from auth

    useEffect(() => {
        fetchHistory();
    }, []);

    const fetchHistory = async () => {
        try {
            setLoading(true);
            const data = await getUserHistory(userId, 20);
            setHistory(data.history || []);
        } catch (err) {
            setError('Failed to load history');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const getRiskBadgeClass = (risk) => {
        switch (risk?.toLowerCase()) {
            case 'low': return 'risk-badge-low';
            case 'medium': return 'risk-badge-medium';
            case 'high': return 'risk-badge-high';
            default: return 'risk-badge-low';
        }
    };

    const formatDate = (dateString) => {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
    };

    if (loading) {
        return (
            <div className="flex justify-center items-center py-16">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-600 mx-auto mb-4"></div>
                    <p className="text-gray-600">Loading history...</p>
                </div>
            </div>
        );
    }

    return (
        <div className="animate-fade-in">
            <div className="text-center mb-8">
                <h1 className="text-4xl font-bold gradient-text mb-2">
                    Assessment History
                </h1>
                <p className="text-gray-600">Track your health assessments over time</p>
            </div>

            {error && (
                <div className="card bg-danger-50 border-danger-200 text-center mb-6">
                    <p className="text-danger-700">{error}</p>
                </div>
            )}

            {history.length === 0 ? (
                <div className="card text-center py-12">
                    <div className="text-6xl mb-4">📝</div>
                    <h2 className="text-2xl font-bold text-gray-800 mb-3">No History Yet</h2>
                    <p className="text-gray-600 mb-6">
                        Your assessment history will appear here after you complete your first evaluation
                    </p>
                    <button
                        onClick={() => navigate('/')}
                        className="btn-primary"
                    >
                        Start Your First Assessment
                    </button>
                </div>
            ) : (
                <>
                    {/* Summary Stats */}
                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
                        <div className="card text-center bg-gradient-to-br from-primary-50 to-primary-100">
                            <p className="text-sm text-gray-600 mb-1">Total Assessments</p>
                            <p className="text-3xl font-bold text-primary-700">{history.length}</p>
                        </div>
                        <div className="card text-center bg-gradient-to-br from-success-50 to-success-100">
                            <p className="text-sm text-gray-600 mb-1">Low Risk</p>
                            <p className="text-3xl font-bold text-success-700">
                                {history.filter(h => h.overall_risk === 'Low').length}
                            </p>
                        </div>
                        <div className="card text-center bg-gradient-to-br from-warning-50 to-warning-100">
                            <p className="text-sm text-gray-600 mb-1">Medium Risk</p>
                            <p className="text-3xl font-bold text-warning-700">
                                {history.filter(h => h.overall_risk === 'Medium').length}
                            </p>
                        </div>
                        <div className="card text-center bg-gradient-to-br from-danger-50 to-danger-100">
                            <p className="text-sm text-gray-600 mb-1">High Risk</p>
                            <p className="text-3xl font-bold text-danger-700">
                                {history.filter(h => h.overall_risk === 'High').length}
                            </p>
                        </div>
                    </div>

                    {/* History Table */}
                    <div className="card overflow-hidden">
                        <h2 className="section-title">Assessment Records</h2>
                        <div className="overflow-x-auto">
                            <table className="min-w-full divide-y divide-gray-200">
                                <thead className="bg-gray-50">
                                    <tr>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            Date
                                        </th>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            Age / Gender
                                        </th>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            BMI
                                        </th>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            Diabetes
                                        </th>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            Heart Disease
                                        </th>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            Hypertension
                                        </th>
                                        <th className="px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider">
                                            Overall Risk
                                        </th>
                                    </tr>
                                </thead>
                                <tbody className="bg-white divide-y divide-gray-200">
                                    {history.map((item, index) => (
                                        <tr key={index} className="hover:bg-gray-50 transition-colors">
                                            <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                                {formatDate(item.created_at)}
                                            </td>
                                            <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                                {item.age} / {item.gender}
                                            </td>
                                            <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                                {item.bmi?.toFixed(1)}
                                            </td>
                                            <td className="px-6 py-4 whitespace-nowrap">
                                                <span className={getRiskBadgeClass(item.diabetes_risk)}>
                                                    {item.diabetes_risk}
                                                </span>
                                            </td>
                                            <td className="px-6 py-4 whitespace-nowrap">
                                                <span className={getRiskBadgeClass(item.heart_disease_risk)}>
                                                    {item.heart_disease_risk}
                                                </span>
                                            </td>
                                            <td className="px-6 py-4 whitespace-nowrap">
                                                <span className={getRiskBadgeClass(item.hypertension_risk)}>
                                                    {item.hypertension_risk}
                                                </span>
                                            </td>
                                            <td className="px-6 py-4 whitespace-nowrap">
                                                <span className={`${getRiskBadgeClass(item.overall_risk)} font-bold`}>
                                                    {item.overall_risk}
                                                </span>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    </div>

                    {/* Timeline View */}
                    <div className="card mt-8">
                        <h2 className="section-title">Risk Timeline</h2>
                        <div className="space-y-4">
                            {history.slice(0, 5).map((item, index) => (
                                <div key={index} className="flex items-start space-x-4">
                                    <div className="flex-shrink-0">
                                        <div className={`w-12 h-12 rounded-full flex items-center justify-center ${item.overall_risk === 'Low' ? 'bg-success-100 text-success-700' :
                                                item.overall_risk === 'Medium' ? 'bg-warning-100 text-warning-700' :
                                                    'bg-danger-100 text-danger-700'
                                            }`}>
                                            {item.overall_risk === 'Low' ? '✓' : item.overall_risk === 'Medium' ? '⚠' : '⚠'}
                                        </div>
                                    </div>
                                    <div className="flex-1 bg-gray-50 rounded-lg p-4">
                                        <div className="flex justify-between items-start mb-2">
                                            <p className="font-semibold text-gray-800">
                                                Assessment #{history.length - index}
                                            </p>
                                            <span className="text-sm text-gray-600">{formatDate(item.created_at)}</span>
                                        </div>
                                        <div className="grid grid-cols-3 gap-4 text-sm">
                                            <div>
                                                <p className="text-gray-600">Diabetes</p>
                                                <p className="font-semibold">{item.diabetes_risk}</p>
                                            </div>
                                            <div>
                                                <p className="text-gray-600">Heart Disease</p>
                                                <p className="font-semibold">{item.heart_disease_risk}</p>
                                            </div>
                                            <div>
                                                <p className="text-gray-600">Hypertension</p>
                                                <p className="font-semibold">{item.hypertension_risk}</p>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </>
            )}
        </div>
    );
}

export default History;
