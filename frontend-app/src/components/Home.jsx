import { useState, useEffect } from 'react';
import './Home.css';

const Home = ({ setActiveScreen }) => {
    const [stats, setStats] = useState({
        providers: 0,
        savings: 0,
        users: 0,
        rating: 0
    });

    useEffect(() => {
        // Animate numbers on load
        const duration = 2000;
        const steps = 60;
        const interval = duration / steps;

        const targets = {
            providers: 500,
            savings: 2500000,
            users: 10000,
            rating: 4.9
        };

        let step = 0;
        const timer = setInterval(() => {
            step++;
            const progress = step / steps;

            setStats({
                providers: Math.floor(targets.providers * progress),
                savings: Math.floor(targets.savings * progress),
                users: Math.floor(targets.users * progress),
                rating: (targets.rating * progress).toFixed(1)
            });

            if (step >= steps) clearInterval(timer);
        }, interval);

        return () => clearInterval(timer);
    }, []);

    const features = [
        {
            icon: '$',
            title: 'Smart Cost Estimation',
            description: 'AI-powered analysis with government scheme suggestions. Get accurate cost estimates before treatment.',
            color: 'teal',
            action: () => setActiveScreen('cost')
        },
        {
            icon: '✓',
            title: 'Bill Verification',
            description: 'OCR + AI summarization + BIS compliance checking. Detect overcharges automatically.',
            color: 'cyan',
            action: () => setActiveScreen('bill')
        },
        {
            icon: '+',
            title: 'Provider Directory',
            description: 'Search and compare healthcare providers. Find the best match for your needs.',
            color: 'blue',
            action: () => setActiveScreen('provider')
        },
        {
            icon: '≡',
            title: 'Government Schemes',
            description: 'Automatic eligibility matching for Ayushman Bharat, RSBY, ESI, and more.',
            color: 'teal',
            action: () => setActiveScreen('cost')
        },
        {
            icon: '◉',
            title: 'Insurance Tracking',
            description: 'Track deductibles, coverage, and claims. Know your out-of-pocket costs.',
            color: 'cyan',
            action: () => setActiveScreen('insurance')
        },
        {
            icon: '★',
            title: 'BIS Certified',
            description: 'Only platform with BIS IS 19493:2025 compliance. Verified pricing standards.',
            color: 'blue',
            action: () => { }
        }
    ];

    return (
        <div className="home-screen">
            {/* Hero Section */}
            <section className="hero">
                <div className="hero-content slide-up">
                    <div className="hero-badge">
                        <span className="badge-icon">🏆</span>
                        <span>BIS IS 19493:2025 Certified</span>
                    </div>

                    <h1 className="hero-title">
                        Make <span className="gradient-text">Informed</span> Healthcare Decisions
                    </h1>

                    <p className="hero-description">
                        Compare costs, verify bills, find quality providers, and access government schemes
                        — all in one transparent platform
                    </p>

                    <div className="hero-actions">
                        <button className="btn btn-primary btn-large" onClick={() => setActiveScreen('cost')}>
                            <span>Get Cost Estimate</span>
                            <span className="btn-icon">→</span>
                        </button>
                        <button className="btn btn-secondary btn-large" onClick={() => setActiveScreen('bill')}>
                            <span>Verify Bill</span>
                            <span className="btn-icon">📄</span>
                        </button>
                    </div>

                    {/* Stats */}
                    <div className="hero-stats">
                        <div className="stat-item scale-in">
                            <div className="stat-value">{stats.providers}+</div>
                            <div className="stat-label">Healthcare Providers</div>
                        </div>
                        <div className="stat-item scale-in" style={{ animationDelay: '0.1s' }}>
                            <div className="stat-value">₹{(stats.savings / 100000).toFixed(1)}L+</div>
                            <div className="stat-label">Total Savings</div>
                        </div>
                        <div className="stat-item scale-in" style={{ animationDelay: '0.2s' }}>
                            <div className="stat-value">{(stats.users / 1000).toFixed(0)}K+</div>
                            <div className="stat-label">Happy Users</div>
                        </div>
                        <div className="stat-item scale-in" style={{ animationDelay: '0.3s' }}>
                            <div className="stat-value">{stats.rating}⭐</div>
                            <div className="stat-label">Average Rating</div>
                        </div>
                    </div>
                </div>

                {/* Floating Elements - Removed for professional look */}
            </section>

            {/* Features Grid */}
            <section className="features-section">
                <div className="section-header">
                    <h2 className="section-title">Powerful Features</h2>
                    <p className="section-description">
                        Everything you need to make informed healthcare decisions
                    </p>
                </div>

                <div className="features-grid">
                    {features.map((feature, index) => (
                        <div
                            key={index}
                            className="feature-card glass"
                            style={{ animationDelay: `${index * 0.1}s` }}
                            onClick={feature.action}
                        >
                            <div className="feature-icon-wrapper">
                                <div className={`feature-icon bg-gradient-${feature.color}`}>
                                    {feature.icon}
                                </div>
                            </div>

                            <h3 className="feature-title">{feature.title}</h3>
                            <p className="feature-description">{feature.description}</p>

                            <div className="feature-arrow">→</div>

                            <div className="feature-glow"></div>
                        </div>
                    ))}
                </div>
            </section>

            {/* How It Works */}
            <section className="how-it-works">
                <div className="section-header">
                    <h2 className="section-title">How It Works</h2>
                    <p className="section-description">
                        Get started in 3 simple steps
                    </p>
                </div>

                <div className="steps-container">
                    <div className="step-item">
                        <div className="step-number">1</div>
                        <div className="step-content">
                            <h3>Enter Your Information</h3>
                            <p>Tell us about your treatment needs, symptoms, or upload your bill</p>
                        </div>
                    </div>

                    <div className="step-connector"></div>

                    <div className="step-item">
                        <div className="step-number">2</div>
                        <div className="step-content">
                            <h3>AI Analysis</h3>
                            <p>Our AI analyzes your data and cross-checks with BIS standards</p>
                        </div>
                    </div>

                    <div className="step-connector"></div>

                    <div className="step-item">
                        <div className="step-number">3</div>
                        <div className="step-content">
                            <h3>Get Results</h3>
                            <p>Receive detailed insights, cost estimates, and recommendations</p>
                        </div>
                    </div>
                </div>
            </section>

            {/* CTA Section */}
            <section className="cta-section glass">
                <div className="cta-content">
                    <h2 className="cta-title">Ready to Take Control of Your Healthcare Costs?</h2>
                    <p className="cta-description">
                        Join thousands of patients making informed healthcare decisions
                    </p>
                    <button className="btn btn-primary btn-large" onClick={() => setActiveScreen('cost')}>
                        <span>Get Started Now</span>
                        <span className="btn-icon">→</span>
                    </button>
                </div>
            </section>
        </div>
    );
};

export default Home;
