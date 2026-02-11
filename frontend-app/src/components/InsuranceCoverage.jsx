import './InsuranceCoverage.css';

const InsuranceCoverage = () => {
    return (
        <div className="insurance-screen">
            <h1>My Insurance Coverage</h1>

            {/* Insurance Card */}
            <div className="insurance-card">
                <h3>Star Health Insurance</h3>
                <div className="insurance-info">
                    <div className="info-item">
                        <div className="info-label">Member ID</div>
                        <div className="info-value">SH123456789</div>
                    </div>
                    <div className="info-item">
                        <div className="info-label">Policy Number</div>
                        <div className="info-value">POL-00112</div>
                    </div>
                    <div className="info-item">
                        <div className="info-label">Plan Type</div>
                        <div className="info-value">Family Floater</div>
                    </div>
                    <div className="info-item">
                        <div className="info-label">Effective Date</div>
                        <div className="info-value">Jan 1, 2026</div>
                    </div>
                </div>
            </div>

            <h2 style={{ marginTop: '2rem' }}>2026 Benefit Summary</h2>

            {/* Deductible Progress */}
            <div className="cost-breakdown">
                <div className="breakdown-item">
                    <span>Annual Deductible</span>
                    <span>₹60,000</span>
                </div>
                <div className="breakdown-item">
                    <span>Deductible Met (as of Feb 10)</span>
                    <span style={{ color: '#10b981' }}>₹36,000 (60%)</span>
                </div>
                <div className="breakdown-item">
                    <span>Remaining Deductible</span>
                    <span style={{ color: '#f59e0b' }}>₹24,000</span>
                </div>
            </div>

            <div className="progress-container">
                <div className="progress-label">
                    <span>Deductible Progress</span>
                    <span>₹36,000 / ₹60,000</span>
                </div>
                <div className="progress-bar">
                    <div className="progress-fill" style={{ width: '60%' }}></div>
                </div>
            </div>

            {/* Out-of-Pocket Maximum */}
            <div className="cost-breakdown">
                <div className="breakdown-item">
                    <span>Out-of-Pocket Maximum</span>
                    <span>₹1,80,000</span>
                </div>
                <div className="breakdown-item">
                    <span>Amount Applied to OOP Max</span>
                    <span style={{ color: '#10b981' }}>₹73,500 (41%)</span>
                </div>
                <div className="breakdown-item">
                    <span>Remaining Until Max</span>
                    <span>₹1,06,500</span>
                </div>
            </div>

            <div className="progress-container">
                <div className="progress-label">
                    <span>Out-of-Pocket Maximum Progress</span>
                    <span>₹73,500 / ₹1,80,000</span>
                </div>
                <div className="progress-bar">
                    <div className="progress-fill" style={{ width: '41%' }}></div>
                </div>
            </div>

            <h2 style={{ marginTop: '2rem' }}>Coverage Details</h2>

            <div className="card-grid">
                <div className="coverage-card">
                    <h3>Primary Care</h3>
                    <p><strong>Copay:</strong> ₹500 per visit</p>
                    <p><strong>Coverage:</strong> 100% after copay</p>
                </div>
                <div className="coverage-card">
                    <h3>Specialist</h3>
                    <p><strong>Copay:</strong> ₹1,000 per visit</p>
                    <p><strong>Coverage:</strong> 80% after deductible</p>
                </div>
                <div className="coverage-card">
                    <h3>Emergency Room</h3>
                    <p><strong>Copay:</strong> ₹7,000 per visit</p>
                    <p><strong>Coverage:</strong> 80% after deductible</p>
                </div>
                <div className="coverage-card">
                    <h3>Prescription Drugs</h3>
                    <p><strong>Generic:</strong> ₹200 copay</p>
                    <p><strong>Brand:</strong> ₹800 copay</p>
                </div>
                <div className="coverage-card">
                    <h3>Hospital Stay</h3>
                    <p><strong>Coverage:</strong> 80% after deductible</p>
                    <p><strong>Prior Auth:</strong> Required</p>
                </div>
                <div className="coverage-card">
                    <h3>Mental Health</h3>
                    <p><strong>Copay:</strong> ₹500 per visit</p>
                    <p><strong>Coverage:</strong> Same as primary care</p>
                </div>
            </div>

            <h2 style={{ marginTop: '2rem' }}>Recent Claims</h2>

            <div className="timeline">
                <div className="timeline-item">
                    <div className="timeline-dot"></div>
                    <div className="timeline-content">
                        <strong>Annual Physical</strong><br />
                        <span style={{ color: '#718096' }}>Dr. Sharma • Feb 5, 2026</span><br />
                        <span style={{ color: '#10b981' }}>✓ Covered 100% - Preventive care</span>
                    </div>
                </div>
                <div className="timeline-item">
                    <div className="timeline-dot"></div>
                    <div className="timeline-content">
                        <strong>Cardiology Consultation</strong><br />
                        <span style={{ color: '#718096' }}>Dr. Patel • Jan 28, 2026</span><br />
                        Total: ₹7,000 | You paid: ₹1,000 (copay)
                    </div>
                </div>
                <div className="timeline-item">
                    <div className="timeline-dot"></div>
                    <div className="timeline-content">
                        <strong>Knee MRI</strong><br />
                        <span style={{ color: '#718096' }}>City Imaging Center • Jan 15, 2026</span><br />
                        Total: ₹30,000 | You paid: ₹23,000 (applied to deductible)
                    </div>
                </div>
            </div>

            <div className="btn-group">
                <button className="btn btn-primary">Download Insurance Card</button>
                <button className="btn btn-secondary">View All Claims</button>
            </div>
        </div>
    );
};

export default InsuranceCoverage;
