import { useState } from 'react';
import axios from 'axios';
import './CostEstimation.css';

const CostEstimation = ({ showNotification }) => {
    const [step, setStep] = useState(1);
    const [loading, setLoading] = useState(false);
    const [formData, setFormData] = useState({
        treatment: '',
        symptoms: '',
        duration: '',
        previousTreatment: '',
        age: '',
        incomeLevel: 'middle',
        location: 'Pune',
        insurance: false
    });
    const [results, setResults] = useState(null);

    const steps = [
        { number: 1, title: 'Treatment Info', icon: '💊' },
        { number: 2, title: 'Medical History', icon: '📋' },
        { number: 3, title: 'Personal Details', icon: '👤' },
        { number: 4, title: 'Results', icon: '📊' }
    ];

    const handleNext = async () => {
        if (step === 3) {
            await handleSubmit();
        } else {
            setStep(step + 1);
        }
    };

    const handleSubmit = async () => {
        setLoading(true);
        setStep(4);

        try {
            // Step 1: Analyze symptoms
            const symptomResponse = await axios.post('http://localhost:8000/api/ai/analyze-symptoms', {
                treatment: formData.treatment,
                symptoms: formData.symptoms,
                duration: formData.duration,
                previous_treatment: formData.previousTreatment
            });

            // Step 2: Get cost estimate
            const costResponse = await axios.post('http://localhost:8000/api/cost/estimate', {
                treatment_type: formData.treatment,
                city: formData.location,
                insurance_coverage: formData.insurance
            });

            // Step 3: Get government schemes
            const schemesResponse = await axios.post('http://localhost:8000/api/schemes/suggest', {
                age: parseInt(formData.age),
                income_level: formData.incomeLevel,
                location: formData.location,
                treatment_type: formData.treatment,
                estimated_cost: costResponse.data.estimated_cost
            });

            setResults({
                analysis: symptomResponse.data,
                cost: costResponse.data,
                schemes: schemesResponse.data
            });

            showNotification('Cost estimation completed successfully!', 'success');
        } catch (error) {
            console.error('Estimation error:', error);
            showNotification('Error getting estimate. Showing sample data.', 'warning');

            // Fallback mock data
            setResults({
                analysis: {
                    summary: 'Based on your symptoms, knee replacement surgery may be recommended.',
                    surgery_required: true,
                    estimated_days: 7,
                    urgency: 'Medium',
                    recommendations: [
                        'Consult with an orthopedic specialist',
                        'Get X-ray and MRI scans',
                        'Consider physical therapy first',
                        'Review insurance coverage'
                    ]
                },
                cost: {
                    estimated_cost: 350000,
                    cost_range: { min: 300000, max: 400000 },
                    breakdown: [
                        { category: 'Surgery', amount: 200000 },
                        { category: 'Hospital Stay', amount: 80000 },
                        { category: 'Medications', amount: 30000 },
                        { category: 'Tests', amount: 20000 },
                        { category: 'Follow-up', amount: 20000 }
                    ]
                },
                schemes: [
                    {
                        name: 'Ayushman Bharat (PM-JAY)',
                        max_coverage: 500000,
                        estimated_benefit: 350000,
                        coverage_percentage: 100,
                        eligibility: 'Families below poverty line and vulnerable groups',
                        application_process: 'Visit nearest Ayushman Mitra or apply online',
                        website: 'https://pmjay.gov.in'
                    }
                ]
            });
        } finally {
            setLoading(false);
        }
    };

    const updateFormData = (field, value) => {
        setFormData({ ...formData, [field]: value });
    };

    return (
        <div className="cost-estimation-screen">
            <div className="estimation-header">
                <h1 className="page-title gradient-text">Smart Cost Estimation</h1>
                <p className="page-description">Get AI-powered cost estimates with government scheme suggestions</p>
            </div>

            {/* Progress Steps */}
            <div className="progress-steps">
                {steps.map((s) => (
                    <div
                        key={s.number}
                        className={`progress-step ${step >= s.number ? 'active' : ''} ${step > s.number ? 'completed' : ''}`}
                    >
                        <div className="step-circle">
                            {step > s.number ? '✓' : s.icon}
                        </div>
                        <div className="step-label">{s.title}</div>
                        {s.number < steps.length && <div className="step-line"></div>}
                    </div>
                ))}
            </div>

            {/* Form Steps */}
            <div className="form-container glass">
                {step === 1 && (
                    <div className="form-step slide-in">
                        <h2 className="step-title">Tell us about your treatment</h2>

                        <div className="form-group">
                            <label className="form-label">Treatment Type</label>
                            <input
                                type="text"
                                className="form-input"
                                placeholder="e.g., Knee Replacement, Cataract Surgery"
                                value={formData.treatment}
                                onChange={(e) => updateFormData('treatment', e.target.value)}
                            />
                        </div>

                        <div className="form-group">
                            <label className="form-label">Symptoms</label>
                            <textarea
                                className="form-textarea"
                                placeholder="Describe your symptoms in detail..."
                                rows="4"
                                value={formData.symptoms}
                                onChange={(e) => updateFormData('symptoms', e.target.value)}
                            ></textarea>
                        </div>

                        <div className="form-group">
                            <label className="form-label">How long have you had these symptoms?</label>
                            <select
                                className="form-select"
                                value={formData.duration}
                                onChange={(e) => updateFormData('duration', e.target.value)}
                            >
                                <option value="">Select duration</option>
                                <option value="Less than 1 month">Less than 1 month</option>
                                <option value="1-3 months">1-3 months</option>
                                <option value="3-6 months">3-6 months</option>
                                <option value="More than 6 months">More than 6 months</option>
                            </select>
                        </div>
                    </div>
                )}

                {step === 2 && (
                    <div className="form-step slide-in">
                        <h2 className="step-title">Medical History</h2>

                        <div className="form-group">
                            <label className="form-label">Previous Treatment</label>
                            <textarea
                                className="form-textarea"
                                placeholder="Have you tried any treatments? Medications, therapy, etc."
                                rows="4"
                                value={formData.previousTreatment}
                                onChange={(e) => updateFormData('previousTreatment', e.target.value)}
                            ></textarea>
                        </div>

                        <div className="form-group">
                            <label className="form-label">Do you have health insurance?</label>
                            <div className="radio-group">
                                <label className="radio-label">
                                    <input
                                        type="radio"
                                        checked={formData.insurance === true}
                                        onChange={() => updateFormData('insurance', true)}
                                    />
                                    <span>Yes</span>
                                </label>
                                <label className="radio-label">
                                    <input
                                        type="radio"
                                        checked={formData.insurance === false}
                                        onChange={() => updateFormData('insurance', false)}
                                    />
                                    <span>No</span>
                                </label>
                            </div>
                        </div>
                    </div>
                )}

                {step === 3 && (
                    <div className="form-step slide-in">
                        <h2 className="step-title">Personal Details</h2>

                        <div className="form-row">
                            <div className="form-group">
                                <label className="form-label">Age</label>
                                <input
                                    type="number"
                                    className="form-input"
                                    placeholder="Your age"
                                    value={formData.age}
                                    onChange={(e) => updateFormData('age', e.target.value)}
                                />
                            </div>

                            <div className="form-group">
                                <label className="form-label">Location</label>
                                <select
                                    className="form-select"
                                    value={formData.location}
                                    onChange={(e) => updateFormData('location', e.target.value)}
                                >
                                    <option value="Pune">Pune</option>
                                    <option value="Mumbai">Mumbai</option>
                                </select>
                            </div>
                        </div>

                        <div className="form-group">
                            <label className="form-label">Income Level</label>
                            <select
                                className="form-select"
                                value={formData.incomeLevel}
                                onChange={(e) => updateFormData('incomeLevel', e.target.value)}
                            >
                                <option value="low">Low (Below ₹3 lakhs/year)</option>
                                <option value="middle">Middle (₹3-10 lakhs/year)</option>
                                <option value="high">High (Above ₹10 lakhs/year)</option>
                            </select>
                        </div>
                    </div>
                )}

                {step === 4 && (
                    <div className="results-container">
                        {loading ? (
                            <div className="loading-state">
                                <div className="spinner-large"></div>
                                <h3>Analyzing your information...</h3>
                                <p>This may take a few moments</p>
                            </div>
                        ) : results && (
                            <div className="results-content fade-in">
                                {/* AI Analysis */}
                                <div className="result-card glass">
                                    <div className="result-header">
                                        <h3>🤖 AI Analysis</h3>
                                    </div>
                                    <div className="result-body">
                                        <p className="analysis-summary">{results.analysis.summary}</p>

                                        <div className="analysis-details">
                                            <div className="detail-item">
                                                <span className="detail-label">Surgery Required:</span>
                                                <span className={`detail-value ${results.analysis.surgery_required ? 'text-warning' : 'text-success'}`}>
                                                    {results.analysis.surgery_required ? 'Yes' : 'No'}
                                                </span>
                                            </div>
                                            <div className="detail-item">
                                                <span className="detail-label">Estimated Duration:</span>
                                                <span className="detail-value">{results.analysis.estimated_days} days</span>
                                            </div>
                                            <div className="detail-item">
                                                <span className="detail-label">Urgency:</span>
                                                <span className={`detail-value urgency-${results.analysis.urgency.toLowerCase()}`}>
                                                    {results.analysis.urgency}
                                                </span>
                                            </div>
                                        </div>

                                        <div className="recommendations">
                                            <h4>Recommendations:</h4>
                                            <ul>
                                                {results.analysis.recommendations.map((rec, idx) => (
                                                    <li key={idx}>{rec}</li>
                                                ))}
                                            </ul>
                                        </div>
                                    </div>
                                </div>

                                {/* Cost Breakdown */}
                                <div className="result-card glass">
                                    <div className="result-header">
                                        <h3>💰 Cost Estimate</h3>
                                    </div>
                                    <div className="result-body">
                                        <div className="cost-summary">
                                            <div className="cost-amount">₹{results.cost.estimated_cost.toLocaleString()}</div>
                                            <div className="cost-range">
                                                Range: ₹{results.cost.cost_range.min.toLocaleString()} - ₹{results.cost.cost_range.max.toLocaleString()}
                                            </div>
                                        </div>

                                        <div className="cost-breakdown">
                                            {results.cost.breakdown.map((item, idx) => (
                                                <div key={idx} className="breakdown-item">
                                                    <span className="breakdown-label">{item.category}</span>
                                                    <span className="breakdown-amount">₹{item.amount.toLocaleString()}</span>
                                                    <div className="breakdown-bar">
                                                        <div
                                                            className="breakdown-fill"
                                                            style={{ width: `${(item.amount / results.cost.estimated_cost) * 100}%` }}
                                                        ></div>
                                                    </div>
                                                </div>
                                            ))}
                                        </div>
                                    </div>
                                </div>

                                {/* Government Schemes */}
                                {results.schemes.length > 0 && (
                                    <div className="result-card glass">
                                        <div className="result-header">
                                            <h3>🏛️ Government Schemes ({results.schemes.length})</h3>
                                        </div>
                                        <div className="result-body">
                                            {results.schemes.map((scheme, idx) => (
                                                <div key={idx} className="scheme-card">
                                                    <div className="scheme-header">
                                                        <h4>{scheme.name}</h4>
                                                        <div className="scheme-coverage">
                                                            {scheme.coverage_percentage}% Coverage
                                                        </div>
                                                    </div>
                                                    <div className="scheme-details">
                                                        <div className="scheme-row">
                                                            <span>Max Coverage:</span>
                                                            <span className="scheme-value">₹{scheme.max_coverage.toLocaleString()}</span>
                                                        </div>
                                                        <div className="scheme-row">
                                                            <span>Your Benefit:</span>
                                                            <span className="scheme-value text-success">₹{scheme.estimated_benefit.toLocaleString()}</span>
                                                        </div>
                                                        <div className="scheme-info">
                                                            <p><strong>Eligibility:</strong> {scheme.eligibility}</p>
                                                            <p><strong>How to Apply:</strong> {scheme.application_process}</p>
                                                            {scheme.website && (
                                                                <a href={scheme.website} target="_blank" rel="noopener noreferrer" className="scheme-link">
                                                                    Visit Website →
                                                                </a>
                                                            )}
                                                        </div>
                                                    </div>
                                                </div>
                                            ))}
                                        </div>
                                    </div>
                                )}
                            </div>
                        )}
                    </div>
                )}

                {/* Navigation Buttons */}
                {step < 4 && (
                    <div className="form-actions">
                        {step > 1 && (
                            <button
                                className="btn btn-secondary btn-large"
                                onClick={() => setStep(step - 1)}
                            >
                                ← Back
                            </button>
                        )}
                        <button
                            className="btn btn-primary btn-large"
                            onClick={handleNext}
                            disabled={
                                (step === 1 && (!formData.treatment || !formData.symptoms || !formData.duration)) ||
                                (step === 3 && !formData.age)
                            }
                        >
                            {step === 3 ? 'Get Estimate' : 'Next →'}
                        </button>
                    </div>
                )}

                {step === 4 && !loading && (
                    <div className="form-actions">
                        <button
                            className="btn btn-secondary btn-large"
                            onClick={() => {
                                setStep(1);
                                setResults(null);
                            }}
                        >
                            Start New Estimate
                        </button>
                        <button className="btn btn-primary btn-large">
                            Save Estimate
                        </button>
                    </div>
                )}
            </div>
        </div>
    );
};

export default CostEstimation;
