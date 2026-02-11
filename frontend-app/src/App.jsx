import { useState, useEffect } from 'react';
import './App.css';
import Navbar from './components/Navbar';
import Home from './components/Home';
import ProviderSearch from './components/ProviderSearch';
import CostEstimation from './components/CostEstimation';
import BillVerification from './components/BillVerification';
import InsuranceCoverage from './components/InsuranceCoverage';
import Footer from './components/Footer';
import Notification from './components/Notification';

function App() {
  const [activeScreen, setActiveScreen] = useState('home');
  const [notification, setNotification] = useState(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Simulate initial load
    setTimeout(() => setIsLoading(false), 1000);
  }, []);

  const showNotification = (message, type = 'success') => {
    setNotification({ message, type });
    setTimeout(() => setNotification(null), 5000);
  };

  if (isLoading) {
    return (
      <div className="loading-screen">
        <div className="loading-content">
          <div className="logo-loader">
            <div className="pulse-ring"></div>
            <div className="pulse-ring delay-1"></div>
            <div className="pulse-ring delay-2"></div>
            <div className="logo-icon">💙</div>
          </div>
          <h2 className="gradient-text">HealthClear</h2>
          <p>Loading your healthcare platform...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <Navbar activeScreen={activeScreen} setActiveScreen={setActiveScreen} />

      <main className="main-content">
        <div className="content-wrapper fade-in">
          {activeScreen === 'home' && <Home setActiveScreen={setActiveScreen} />}
          {activeScreen === 'provider' && <ProviderSearch showNotification={showNotification} />}
          {activeScreen === 'cost' && <CostEstimation showNotification={showNotification} />}
          {activeScreen === 'bill' && <BillVerification showNotification={showNotification} />}
          {activeScreen === 'insurance' && <InsuranceCoverage />}
        </div>
      </main>

      <Footer />

      {notification && (
        <Notification
          message={notification.message}
          type={notification.type}
          onClose={() => setNotification(null)}
        />
      )}
    </div>
  );
}

export default App;
