import { useState } from 'react';
import axios from 'axios';
import './BillVerification.css';

const BillVerification = () => {
    const [file, setFile] = useState(null);
    const [preview, setPreview] = useState(null);
    const [loading, setLoading] = useState(false);
    const [results, setResults] = useState(null);
    const [roomCategory, setRoomCategory] = useState('Private');

    const handleFileChange = (e) => {
        const selectedFile = e.target.files[0];
        if (selectedFile) {
            setFile(selectedFile);
            setPreview(URL.createObjectURL(selectedFile));
            setResults(null);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        const droppedFile = e.dataTransfer.files[0];
        if (droppedFile) {
            setFile(droppedFile);
            setPreview(URL.createObjectURL(droppedFile));
            setResults(null);
        }
    };

    const handleDragOver = (e) => {
        e.preventDefault();
    };

    const handleVerify = async () => {
        if (!file) return;

        setLoading(true);

        try {
            const formData = new FormData();
            formData.append('file', file);
            formData.append('room_category', roomCategory);

            // Step 1: Upload and OCR
            const uploadResponse = await axios.post(
                'http://localhost:8000/api/bills/upload',
                formData,
                {
                    headers: { 'Content-Type': 'multipart/form-data' }
                }
            );

            const billId = uploadResponse.data.bill_id;

            // Step 2: Get LLM Summary
            const summaryResponse = await axios.post(
                'http://localhost:8000/api/ai/summarize-bill',
                { bill_id: billId }
            );

            // Step 3: Verify with BIS
            const verifyResponse = await axios.post(
                'http://localhost:8000/api/bills/verify',
                { bill_id: billId, room_category: roomCategory }
            );

            setResults({
                summary: summaryResponse.data,
                verification: verifyResponse.data
            });
        } catch (error) {
            console.error('Error:', error);
            alert('Error processing bill. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    const downloadDispute = () => {
        // Generate dispute letter
        alert('Dispute letter will be downloaded');
    };

    return (
        <div className="bill-verification-screen">
            <h1>Bill Verification & Analysis</h1>
            <p className="subtitle">Upload your hospital bill for AI-powered analysis and BIS compliance checking</p>

            {!results ? (
                <div className="upload-section">
                    {/* File Upload */}
                    <div
                        className="upload-area"
                        onDrop={handleDrop}
                        onDragOver={handleDragOver}
                        onClick={() => document.getElementById('file-input').click()}
                    >
                        {preview ? (
                            <div className="preview-container">
                                <img src={preview} alt="Bill preview" className="bill-preview" />
                                <p className="file-info">
                                    📄 {file.name} ({(file.size / 1024).toFixed(2)} KB)
                                </p>
                            </div>
                        ) : (
                            <div className="upload-placeholder">
                                <div className="upload-icon">📤</div>
                                <h3>Drop your bill here or click to upload</h3>
                                <p>Supports: JPG, PNG, PDF</p>
                            </div>
                        )}
                    </div>
                    <input
                        id="file-input"
                        type="file"
                        accept="image/*,.pdf"
                        onChange={handleFileChange}
                        style={{ display: 'none' }}
                    />

                    {/* Room Category Selection */}
                    {file && (
                        <div className="room-selection">
                            <label>Room Category</label>
                            <div className="room-buttons">
                                <button
                                    className={`room-btn ${roomCategory === 'General' ? 'active' : ''}`}
                                    onClick={() => setRoomCategory('General')}
                                >
                                    General Ward
                                </button>
                                <button
                                    className={`room-btn ${roomCategory === 'Semi-Private' ? 'active' : ''}`}
                                    onClick={() => setRoomCategory('Semi-Private')}
                                >
                                    Semi-Private
                                </button>
                                <button
                                    className={`room-btn ${roomCategory === 'Private' ? 'active' : ''}`}
                                    onClick={() => setRoomCategory('Private')}
                                >
                                    Private Room
                                </button>
                            </div>
                        </div>
                    )}

                    {/* Verify Button */}
                    {file && (
                        <button
                            className="btn btn-primary btn-large"
                            onClick={handleVerify}
                            disabled={loading}
                        >
                            {loading ? 'Analyzing Bill...' : 'Verify Bill 🔍'}
                        </button>
                    )}
                </div>
            ) : (
                <div className="results-section">
                    {/* AI Summary */}
                    <div className="result-card ai-summary">
                        <h2>🤖 AI Bill Summary</h2>
                        <div className="summary-content">
                            <p className="summary-text">{results.summary.plain_language_summary}</p>

                            <div className="key-findings">
                                <h3>Key Findings:</h3>
                                <ul>
                                    {results.summary.key_findings.map((finding, index) => (
                                        <li key={index}>{finding}</li>
                                    ))}
                                </ul>
                            </div>

                            {results.summary.unusual_charges.length > 0 && (
                                <div className="unusual-charges">
                                    <h3>⚠️ Unusual Charges Detected:</h3>
                                    <ul>
                                        {results.summary.unusual_charges.map((charge, index) => (
                                            <li key={index} className="warning-item">{charge}</li>
                                        ))}
                                    </ul>
                                </div>
                            )}
                        </div>
                    </div>

                    {/* BIS Compliance */}
                    <div className="result-card compliance-card">
                        <h2>📋 BIS IS 19493:2025 Compliance</h2>

                        <div className="compliance-score">
                            <div className="score-circle">
                                <div className="score-value">{results.verification.compliance_score}</div>
                                <div className="score-label">Compliance Score</div>
                            </div>
                            <div className="score-description">
                                {results.verification.compliance_score >= 90 && (
                                    <p className="score-excellent">✓ Excellent compliance</p>
                                )}
                                {results.verification.compliance_score >= 70 && results.verification.compliance_score < 90 && (
                                    <p className="score-good">Good compliance with minor issues</p>
                                )}
                                {results.verification.compliance_score < 70 && (
                                    <p className="score-poor">⚠️ Significant compliance issues found</p>
                                )}
                            </div>
                        </div>

                        {/* Category Breakdown */}
                        <div className="category-breakdown">
                            <h3>Category Breakdown</h3>
                            {results.verification.category_breakdown.map((category, index) => (
                                <div key={index} className="category-item">
                                    <div className="category-header">
                                        <span>{category.name}</span>
                                        <span className={category.compliant ? 'compliant' : 'non-compliant'}>
                                            {category.compliant ? '✓ Compliant' : '✗ Non-compliant'}
                                        </span>
                                    </div>
                                    <div className="category-bar">
                                        <div
                                            className="category-fill"
                                            style={{
                                                width: `${category.score}%`,
                                                background: category.score >= 80 ? '#10b981' : category.score >= 60 ? '#f59e0b' : '#ef4444'
                                            }}
                                        ></div>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>

                    {/* Overcharging Detection */}
                    {results.verification.overcharges.length > 0 && (
                        <div className="result-card overcharge-card">
                            <h2>💰 Overcharging Detected</h2>
                            <p className="savings-highlight">
                                Potential Savings: <strong>₹{results.verification.total_overcharge.toLocaleString()}</strong>
                            </p>

                            <table className="overcharge-table">
                                <thead>
                                    <tr>
                                        <th>Item</th>
                                        <th>Charged</th>
                                        <th>BIS Standard</th>
                                        <th>Overcharge</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {results.verification.overcharges.map((item, index) => (
                                        <tr key={index}>
                                            <td>{item.item_name}</td>
                                            <td>₹{item.charged_amount.toLocaleString()}</td>
                                            <td>₹{item.standard_amount.toLocaleString()}</td>
                                            <td className="overcharge-amount">
                                                +₹{item.overcharge_amount.toLocaleString()}
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    )}

                    {/* Action Buttons */}
                    <div className="action-section">
                        <h3>Next Steps</h3>
                        <div className="action-buttons">
                            <button className="btn btn-primary" onClick={downloadDispute}>
                                📄 Download Dispute Letter
                            </button>
                            <button className="btn btn-secondary">
                                💾 Save Report
                            </button>
                            <button className="btn btn-secondary" onClick={() => { setFile(null); setPreview(null); setResults(null); }}>
                                🔄 Verify Another Bill
                            </button>
                        </div>
                    </div>
                </div>
            )}

            {/* Loading Overlay */}
            {loading && (
                <div className="loading-overlay">
                    <div className="loading-spinner"></div>
                    <p>Processing your bill...</p>
                    <div className="loading-steps">
                        <p>✓ Extracting text with OCR</p>
                        <p>✓ AI analyzing bill content</p>
                        <p>✓ Cross-checking with BIS standards</p>
                        <p>⏳ Detecting overcharges...</p>
                    </div>
                </div>
            )}
        </div>
    );
};

export default BillVerification;
