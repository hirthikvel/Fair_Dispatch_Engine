import React, { useState } from 'react';
import HomePage from './pages/HomePage';
import OrderDetailsPage from './pages/OrderDetailsPage';
import OrderDeliveredPage from './pages/OrderDeliveredPage';
import LoginPage from './pages/LoginPage';
import ProfilePopup from './components/ProfilePopup';

function App() {
    const [user, setUser] = useState(null); // Auth State
    const [currentView, setCurrentView] = useState('home');
    const [selectedOrder, setSelectedOrder] = useState(null);
    const [showProfile, setShowProfile] = useState(false);

    const navigate = (view, params = {}) => {
        if (view === 'details' && params.orderId) {
            setSelectedOrder(params);
        }
        setCurrentView(view);
        window.scrollTo(0, 0);
    };

    const handleLogin = (userData) => {
        setUser(userData);
        setCurrentView('home');
    };

    const handleLogout = () => {
        setUser(null);
        setShowProfile(false);
    };

    // If not logged in, show Login Page
    if (!user) {
        return <LoginPage onLogin={handleLogin} />;
    }

    const renderContent = () => {
        switch (currentView) {
            case 'home':
                // Pass user to HomePage for personalized data
                return <HomePage navigate={navigate} onProfileClick={() => setShowProfile(true)} user={user} />;
            case 'details':
                return (
                    <OrderDetailsPage
                        order={selectedOrder}
                        onBack={() => navigate('home')}
                        onProfileClick={() => setShowProfile(true)}
                        onDelivered={() => navigate('delivered')}
                        user={user}
                    />
                );
            case 'delivered':
                return <OrderDeliveredPage onBack={() => navigate('home')} user={user} />;
            default:
                return <HomePage navigate={navigate} onProfileClick={() => setShowProfile(true)} user={user} />;
        }
    };

    return (
        <div className="antialiased min-h-screen relative">
            {renderContent()}

            {/* Global Profile Popup Overlay */}
            {showProfile && (
                <ProfilePopup
                    user={user}
                    onClose={() => setShowProfile(false)}
                    onSignOut={handleLogout}
                />
            )}
        </div>
    );
}

export default App;
