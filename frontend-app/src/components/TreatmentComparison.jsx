import { useState } from 'react';
import './TreatmentComparison.css';

const TreatmentComparison = () => {
    const [selectedProviders, setSelectedProviders] = useState([]);
    const [comparisonData, setComparisonData] = useState(null);

    // Sample providers for comparison
    const availableProviders = [
        {
            id: 'PUN001',
            name: 'Ruby Hall Clinic',
            city: 'Pune',
            rating: 4.5,
            cost: 652340,
            successRate: 94,
            facilities: ['ICU', '24/7 Emergency', 'Advanced OT'],
            insurance: ['Star Health', 'HDFC Ergo', 'ICICI Lombard']
        },
        {
            id: 'PUN002',
            name: 'Sahyadri Hospital',
            city: 'Pune',
            rating: 4.6,
            cost: 598000,
            successRate: 96,
            facilities: ['ICU', '24/7 Emergency', 'Robotic Surgery'],
            insurance: ['Star Health', 'Care Health', 'Max Bupa']
        },
        {
            id: 'MUM001',
            name: 'Lilavati Hospital',
            city: 'Mumbai',
            rating: 4.7,
            cost: 785000,
            successRate: 97,
            facilities: ['ICU', 'NICU', 'Advanced Imaging', 'Robotic Surgery'],
            insurance: ['All Major Insurers']
        }
    ];

    const handleProviderToggle = (provider) => {
        if (selectedProviders.find(p => p.id === provider.id)) {
            setSelectedProviders(selectedProviders.filter(p => p.id !== provider.id));
        } else if (selectedProviders.length < 3) {
            setSelectedProviders([...selectedProviders, provider]);
        }
    };

    const handleCompare = () => {
        if (selectedProviders.length < 2) {
            alert('Please select at least 2 providers to compare');
            return;
        }
        setComparisonData(selectedProviders);
    };

    const getBestValue = () => {
        if (!comparisonData) return null;
        return comparisonData.reduce((best, current) => {
            const currentValue = (current.successRate / current.cost) * 1000000;
            const bestValue = (best.successRate / best.cost) * 1000000;
            return currentValue > bestValue ? current : best;
        });
    };

    return (
        <div className="comparison-container">
            <div className="comparison-header">
                <h2>🔍 Compare Healthcare Providers</h2>
                <p>Select 2-3 providers to compare costs, ratings, and facilities</p>
            </div>

            <div className="provider-selection">
                <h3>Select Providers ({selectedProviders.length}/3)</h3>
                <div className="provider-chips">
                    {availableProviders.map(provider => (
                        <div
                            key={provider.id}
                            className={`provider-chip ${selectedProviders.find(p => p.id === provider.id) ? 'selected' : ''}`}
                            onClick={() => handleProviderToggle(provider)}
                        >
                            <span className="chip-name">{provider.name}</span>
                            <span className="chip-city">{provider.city}</span>
                            <span className="chip-rating">{provider.rating}⭐</span>
                        </div>
                    ))}
                </div>
                <button
                    className="compare-button"
                    onClick={handleCompare}
                    disabled={selectedProviders.length < 2}
                >
                    Compare Selected ({selectedProviders.length})
                </button>
            </div>

            {comparisonData && (
                <div className="comparison-results">
                    <div className="comparison-table">
                        <div className="table-row header-row">
                            <div className="table-cell category-cell">Category</div>
                            {comparisonData.map(provider => (
                                <div key={provider.id} className="table-cell provider-cell">
                                    <div className="provider-name">{provider.name}</div>
                                    <div className="provider-location">{provider.city}</div>
                                </div>
                            ))}
                        </div>

                        <div className="table-row">
                            <div className="table-cell category-cell">Overall Rating</div>
                            {comparisonData.map(provider => (
                                <div key={provider.id} className="table-cell">
                                    <div className="rating-display">
                                        {provider.rating} ⭐
                                    </div>
                                </div>
                            ))}
                        </div>

                        <div className="table-row">
                            <div className="table-cell category-cell">Estimated Cost</div>
                            {comparisonData.map(provider => (
                                <div key={provider.id} className="table-cell">
                                    <div className="cost-display">
                                        ₹{provider.cost.toLocaleString()}
                                    </div>
                                </div>
                            ))}
                        </div>

                        <div className="table-row">
                            <div className="table-cell category-cell">Success Rate</div>
                            {comparisonData.map(provider => (
                                <div key={provider.id} className="table-cell">
                                    <div className="success-rate">
                                        <div className="rate-bar">
                                            <div className="rate-fill" style={{ width: `${provider.successRate}%` }}></div>
                                        </div>
                                        <span>{provider.successRate}%</span>
                                    </div>
                                </div>
                            ))}
                        </div>

                        <div className="table-row">
                            <div className="table-cell category-cell">Facilities</div>
                            {comparisonData.map(provider => (
                                <div key={provider.id} className="table-cell">
                                    <div className="facilities-list">
                                        {provider.facilities.map((facility, idx) => (
                                            <span key={idx} className="facility-badge">✓ {facility}</span>
                                        ))}
                                    </div>
                                </div>
                            ))}
                        </div>

                        <div className="table-row">
                            <div className="table-cell category-cell">Insurance</div>
                            {comparisonData.map(provider => (
                                <div key={provider.id} className="table-cell">
                                    <div className="insurance-list">
                                        {provider.insurance.slice(0, 3).join(', ')}
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>

                    <div className="recommendation-panel">
                        <h3>💡 Our Recommendation</h3>
                        <div className="recommendation-card">
                            <div className="rec-badge">Best Value</div>
                            <h4>{getBestValue()?.name}</h4>
                            <p>Based on success rate and cost-effectiveness</p>
                            <div className="rec-stats">
                                <div className="rec-stat">
                                    <span className="stat-label">Rating</span>
                                    <span className="stat-value">{getBestValue()?.rating}⭐</span>
                                </div>
                                <div className="rec-stat">
                                    <span className="stat-label">Success</span>
                                    <span className="stat-value">{getBestValue()?.successRate}%</span>
                                </div>
                                <div className="rec-stat">
                                    <span className="stat-label">Cost</span>
                                    <span className="stat-value">₹{getBestValue()?.cost.toLocaleString()}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
};

export default TreatmentComparison;
