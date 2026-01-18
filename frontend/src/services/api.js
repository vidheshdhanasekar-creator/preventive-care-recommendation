/**
 * API Service Layer
 * Handles all HTTP requests to the backend
 */

import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Request interceptor for logging
api.interceptors.request.use(
    (config) => {
        console.log('API Request:', config.method?.toUpperCase(), config.url);
        return config;
    },
    (error) => {
        return Promise.reject(error);
    }
);

// Response interceptor for error handling
api.interceptors.response.use(
    (response) => {
        return response;
    },
    (error) => {
        console.error('API Error:', error.response?.data || error.message);
        return Promise.reject(error);
    }
);

/**
 * Health check endpoint
 */
export const healthCheck = async () => {
    const response = await api.get('/health-check');
    return response.data;
};

/**
 * Predict health risks
 */
export const predictHealthRisks = async (healthData) => {
    const response = await api.post('/predict', healthData);
    return response.data;
};

/**
 * Get AI recommendations
 */
export const getRecommendations = async (healthData) => {
    const response = await api.post('/recommend', healthData);
    return response.data;
};

/**
 * Get user history
 */
export const getUserHistory = async (userId, limit = 10) => {
    const response = await api.get(`/history/${userId}`, {
        params: { limit },
    });
    return response.data;
};

export default api;
