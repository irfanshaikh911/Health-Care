import { useState } from 'react'
import axios from 'axios'
import './CostEstimator.css'

const API_BASE_URL = 'http://localhost:8000/api'

function CostEstimator() {
    const [formData, setFormData] = useState({
        procedure: 'knee_replacement',
        city: 'Pune',
        area: 'Koregaon Park',
        roomCategory: 'PVT',
        durationDays: 5,
        insuranceType: 'private',
        coveragePercent: 80,
        age: 65,
        comorbidities: [],
        emergency: false
    })

    const [estimate, setEstimate] = useState(null)
    const [loading, setLoading] = useState(false)

    const procedures = [
        { id: 'knee_replacement', name: 'Knee Replacement', category: 'Orthopedic' },
        { id: 'angioplasty', name: 'Angioplasty', category: 'Cardiology' },
        { id: 'appendectomy', name: 'Appendectomy', category: 'General Surgery' },
        { id: 'c_section', name: 'C-Section', category: 'Maternity' },
        { id: 'mri_scan', name: 'MRI Scan', category: 'Diagnostics' }
    ]

    const handleInputChange = (field, value) => {
        setFormData(prev => ({ ...prev, [field]: value }))
    }

    const calculateEstimate = async () => {
        setLoading(true)

        try {
            const requestData = {
                procedure_type: formData.procedure,
                location: {
                    city: formData.city,
                    area: formData.area
                },
                room_category: formData.roomCategory,
                duration_days: parseInt(formData.durationDays),
                insurance: formData.insuranceType !== 'none' ? {
                    type: formData.insuranceType,
                    coverage_percent: parseFloat(formData.coveragePercent)
                } : null,
                patient_profile: {
                    age: parseInt(formData.age),
                    comorbidities: formData.comorbidities,
                    emergency: formData.emergency
                }
            }

            const response = await axios.post(`${API_BASE_URL}/cost/estimate`, requestData)
            setEstimate(response.data)
        } catch (error) {
            console.error('Error calculating estimate:', error)
            alert('Failed to calculate estimate. Please ensure the backend is running.')
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="cost-estimator">
            <div className="section-header">
                <h2>💰 Cost Estimator</h2>
                <p>Get transparent cost estimates for medical procedures</p>
            </div>

            <div className="estimator-container">
                {/* Input Form */}
                <div className="input-panel">
                    <h3>Procedure Details</h3>

                    {/* Procedure Selection */}
                    <div className="form-group">
                        <label>Procedure:</label>
                        <select
                            value={formData.procedure}
                            onChange={(e) => handleInputChange('procedure', e.target.value)}
                        >
                            {procedures.map(proc => (
                                <option key={proc.id} value={proc.id}>
                                    {proc.name} ({proc.category})
                                </option>
                            ))}
                        </select>
                    </div>

                    {/* Location */}
                    <div className="form-row">
                        <div className="form-group">
                            <label>City:</label>
                            <select
                                value={formData.city}
                                onChange={(e) => handleInputChange('city', e.target.value)}
                            >
                                <option value="Pune">Pune</option>
                                <option value="Mumbai">Mumbai</option>
                            </select>
                        </div>
                        <div className="form-group">
                            <label>Area:</label>
                            <input
                                type="text"
                                value={formData.area}
                                onChange={(e) => handleInputChange('area', e.target.value)}
                                placeholder="e.g., Koregaon Park"
                            />
                        </div>
                    </div>

                    {/* Room Category */}
                    <div className="form-group">
                        <label>Room Category:</label>
                        <div className="room-selector">
                            {['GW', 'SEMI-PVT', 'PVT', 'DELX', 'ICU'].map(cat => (
                                <button
                                    key={cat}
                                    className={formData.roomCategory === cat ? 'active' : ''}
                                    onClick={() => handleInputChange('roomCategory', cat)}
                                >
                                    {cat}
                                </button>
                            ))}
                        </div>
                    </div>

                    {/* Duration */}
                    <div className="form-group">
                        <label>Duration (days): {formData.durationDays}</label>
                        <input
                            type="range"
                            min="1"
                            max="30"
                            value={formData.durationDays}
                            onChange={(e) => handleInputChange('durationDays', e.target.value)}
                        />
                    </div>

                    <h3>Insurance Details</h3>

                    {/* Insurance Type */}
                    <div className="form-group">
                        <label>Insurance Type:</label>
                        <select
                            value={formData.insuranceType}
                            onChange={(e) => handleInputChange('insuranceType', e.target.value)}
                        >
                            <option value="none">No Insurance</option>
                            <option value="ayushman_bharat">Ayushman Bharat</option>
                            <option value="private">Private Insurance</option>
                            <option value="corporate">Corporate Insurance</option>
                        </select>
                    </div>

                    {/* Coverage Percentage */}
                    {formData.insuranceType !== 'none' && (
                        <div className="form-group">
                            <label>Coverage (%): {formData.coveragePercent}%</label>
                            <input
                                type="range"
                                min="0"
                                max="100"
                                value={formData.coveragePercent}
                                onChange={(e) => handleInputChange('coveragePercent', e.target.value)}
                            />
                        </div>
                    )}

                    <h3>Patient Profile</h3>

                    {/* Age */}
                    <div className="form-group">
                        <label>Age: {formData.age}</label>
                        <input
                            type="range"
                            min="1"
                            max="100"
                            value={formData.age}
                            onChange={(e) => handleInputChange('age', e.target.value)}
                        />
                    </div>

                    {/* Emergency */}
                    <div className="form-group checkbox">
                        <label>
                            <input
                                type="checkbox"
                                checked={formData.emergency}
                                onChange={(e) => handleInputChange('emergency', e.target.checked)}
                            />
                            Emergency Procedure (+30%)
                        </label>
                    </div>

                    {/* Calculate Button */}
                    <button
                        className="calculate-button"
                        onClick={calculateEstimate}
                        disabled={loading}
                    >
                        {loading ? 'Calculating...' : '🔍 Calculate Estimate'}
                    </button>
                </div>

                {/* Results Panel */}
                {estimate && (
                    <div className="results-panel">
                        <h3>Cost Estimate</h3>

                        {/* Total Cost */}
                        <div className="total-cost-card">
                            <div className="cost-label">Total Estimated Cost</div>
                            <div className="cost-value">
                                ₹{estimate.total_estimated_cost.toLocaleString()}
                            </div>
                            {estimate.insurance_coverage && (
                                <>
                                    <div className="insurance-breakdown">
                                        <div className="breakdown-item">
                                            <span>Insurance Coverage:</span>
                                            <span className="covered">
                                                -₹{estimate.insurance_coverage.covered_amount.toLocaleString()}
                                            </span>
                                        </div>
                                        <div className="breakdown-item highlight">
                                            <span>Your Out-of-Pocket:</span>
                                            <span className="oop">
                                                ₹{estimate.insurance_coverage.out_of_pocket.toLocaleString()}
                                            </span>
                                        </div>
                                    </div>
                                </>
                            )}
                        </div>

                        {/* Cost Range */}
                        <div className="cost-range-card">
                            <h4>Cost Range</h4>
                            <div className="range-bar">
                                <div className="range-marker low">
                                    <span>Low</span>
                                    <span>₹{(estimate.cost_range.low / 1000).toFixed(0)}K</span>
                                </div>
                                <div className="range-marker avg">
                                    <span>Average</span>
                                    <span>₹{(estimate.cost_range.average / 1000).toFixed(0)}K</span>
                                </div>
                                <div className="range-marker high">
                                    <span>High</span>
                                    <span>₹{(estimate.cost_range.high / 1000).toFixed(0)}K</span>
                                </div>
                            </div>
                        </div>

                        {/* Breakdown */}
                        <div className="breakdown-card">
                            <h4>Cost Breakdown</h4>
                            <div className="breakdown-items">
                                <div className="breakdown-row">
                                    <span>Surgery & Surgeon</span>
                                    <span>₹{estimate.breakdown.surgery_and_surgeon.toLocaleString()}</span>
                                </div>
                                <div className="breakdown-row">
                                    <span>Room & Nursing</span>
                                    <span>₹{estimate.breakdown.room_and_nursing.toLocaleString()}</span>
                                </div>
                                <div className="breakdown-row">
                                    <span>Anesthesia</span>
                                    <span>₹{estimate.breakdown.anesthesia.toLocaleString()}</span>
                                </div>
                                <div className="breakdown-row">
                                    <span>OT Charges</span>
                                    <span>₹{estimate.breakdown.ot_charges.toLocaleString()}</span>
                                </div>
                                {estimate.breakdown.implant > 0 && (
                                    <div className="breakdown-row">
                                        <span>Implant/Stent</span>
                                        <span>₹{estimate.breakdown.implant.toLocaleString()}</span>
                                    </div>
                                )}
                                <div className="breakdown-row">
                                    <span>Diagnostics</span>
                                    <span>₹{estimate.breakdown.diagnostics.toLocaleString()}</span>
                                </div>
                                <div className="breakdown-row">
                                    <span>Medications</span>
                                    <span>₹{estimate.breakdown.medications.toLocaleString()}</span>
                                </div>
                                {estimate.breakdown.physiotherapy > 0 && (
                                    <div className="breakdown-row">
                                        <span>Physiotherapy</span>
                                        <span>₹{estimate.breakdown.physiotherapy.toLocaleString()}</span>
                                    </div>
                                )}
                                {estimate.breakdown.location_adjustment !== 0 && (
                                    <div className="breakdown-row adjustment">
                                        <span>Location Adjustment</span>
                                        <span>+₹{estimate.breakdown.location_adjustment.toLocaleString()}</span>
                                    </div>
                                )}
                                {estimate.breakdown.complexity_adjustment !== 0 && (
                                    <div className="breakdown-row adjustment">
                                        <span>Complexity Adjustment</span>
                                        <span>+₹{estimate.breakdown.complexity_adjustment.toLocaleString()}</span>
                                    </div>
                                )}
                            </div>
                        </div>

                        {/* Confidence */}
                        <div className="confidence-badge">
                            Confidence: {estimate.confidence_level}
                        </div>
                    </div>
                )}
            </div>
        </div>
    )
}

export default CostEstimator
