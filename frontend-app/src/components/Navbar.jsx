import './Navbar.css';

const Navbar = ({ activeScreen, setActiveScreen }) => {
    const navItems = [
        { id: 'home', label: 'Home', icon: '⌂' },
        { id: 'cost', label: 'Cost Estimation', icon: '$' },
        { id: 'bill', label: 'Bill Verification', icon: '✓' },
        { id: 'provider', label: 'Find Providers', icon: '+' },
        { id: 'insurance', label: 'My Coverage', icon: '≡' },
    ];

    return (
        <nav className="navbar glass">
            <div className="navbar-container">
                <div className="navbar-brand" onClick={() => setActiveScreen('home')}>
                    <div className="logo">
                        <div className="logo-icon">✚</div>
                        <div className="logo-text">
                            <span className="logo-name">HealthClear</span>
                            <span className="logo-tagline">Patient-Centric Healthcare</span>
                        </div>
                    </div>
                </div>

                <div className="navbar-menu">
                    {navItems.map((item) => (
                        <button
                            key={item.id}
                            className={`nav-item ${activeScreen === item.id ? 'active' : ''}`}
                            onClick={() => setActiveScreen(item.id)}
                        >
                            <span className="nav-icon">{item.icon}</span>
                            <span className="nav-label">{item.label}</span>
                            {activeScreen === item.id && <div className="active-indicator"></div>}
                        </button>
                    ))}
                </div>

                <div className="navbar-actions">
                    <button className="btn-icon" title="Notifications">
                        <span>●</span>
                        <span className="badge">3</span>
                    </button>
                    <button className="btn-icon" title="Settings">
                        <span>⋮</span>
                    </button>
                    <div className="user-avatar">
                        <img src="https://ui-avatars.com/api/?name=User&background=0891b2&color=fff" alt="User" />
                    </div>
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
