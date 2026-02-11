import './Navigation.css';

const Navigation = () => {
    return (
        <nav className="main-navigation">
            <div className="nav-container">
                <div className="nav-brand">
                    <span className="brand-icon">🏥</span>
                    <span className="brand-name">HealthClear</span>
                </div>

                <div className="nav-links">
                    <a href="#home" className="nav-link">Home</a>
                    <a href="#features" className="nav-link">Features</a>
                    <a href="#about" className="nav-link">About</a>
                    <a href="#contact" className="nav-link">Contact</a>
                </div>

                <div className="nav-actions">
                    <button className="nav-button secondary">Sign In</button>
                    <button className="nav-button primary">Get Started</button>
                </div>

                <button className="mobile-menu-button">☰</button>
            </div>
        </nav>
    );
};

export default Navigation;
