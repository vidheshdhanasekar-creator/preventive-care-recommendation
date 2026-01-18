import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import HealthInputForm from './pages/HealthInputForm';
import Dashboard from './pages/Dashboard';
import History from './pages/History';

function Navigation() {
    const location = useLocation();

    const isActive = (path) => {
        return location.pathname === path;
    };

    return (
        <nav className="bg-white shadow-md border-b border-gray-200">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="flex justify-between items-center h-16">
                    <div className="flex items-center">
                        <Link to="/" className="flex items-center space-x-2">
                            <div className="w-10 h-10 bg-gradient-to-br from-primary-600 to-cyan-600 rounded-lg flex items-center justify-center">
                                <span className="text-white text-xl font-bold">♥</span>
                            </div>
                            <span className="text-xl font-bold gradient-text hidden sm:block">
                                Preventive Care AI
                            </span>
                        </Link>
                    </div>

                    <div className="flex space-x-1">
                        <Link
                            to="/"
                            className={`px-4 py-2 rounded-lg font-medium transition-all duration-200 ${isActive('/')
                                    ? 'bg-primary-100 text-primary-700'
                                    : 'text-gray-600 hover:bg-gray-100'
                                }`}
                        >
                            Health Assessment
                        </Link>
                        <Link
                            to="/dashboard"
                            className={`px-4 py-2 rounded-lg font-medium transition-all duration-200 ${isActive('/dashboard')
                                    ? 'bg-primary-100 text-primary-700'
                                    : 'text-gray-600 hover:bg-gray-100'
                                }`}
                        >
                            Dashboard
                        </Link>
                        <Link
                            to="/history"
                            className={`px-4 py-2 rounded-lg font-medium transition-all duration-200 ${isActive('/history')
                                    ? 'bg-primary-100 text-primary-700'
                                    : 'text-gray-600 hover:bg-gray-100'
                                }`}
                        >
                            History
                        </Link>
                    </div>
                </div>
            </div>
        </nav>
    );
}

function App() {
    return (
        <Router>
            <div className="min-h-screen">
                <Navigation />
                <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                    <Routes>
                        <Route path="/" element={<HealthInputForm />} />
                        <Route path="/dashboard" element={<Dashboard />} />
                        <Route path="/history" element={<History />} />
                    </Routes>
                </main>

                <footer className="bg-white border-t border-gray-200 mt-16">
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
                        <p className="text-center text-gray-600 text-sm">
                            © 2026 Preventive Care AI Platform | Enterprise Healthcare Solution
                        </p>
                    </div>
                </footer>
            </div>
        </Router>
    );
}

export default App;
