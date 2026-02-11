import './Footer.css';

const Footer = () => {
    const currentYear = new Date().getFullYear();

    return (
        <footer className="footer glass-dark">
            <div className="footer-container">
                <div className="footer-section">
                    <h3 className="footer-title gradient-text">HealthClear</h3>
                    <p className="footer-description">
                        Patient-centric healthcare platform with BIS IS 19493:2025 compliance
                    </p>
                    <div className="footer-badges">
                        <span className="badge-item">🏆 BIS Certified</span>
                        <span className="badge-item">🤖 AI-Powered</span>
                        <span className="badge-item">🔒 HIPAA Compliant</span>
                    </div>
                </div>

                <div className="footer-section">
                    <h4 className="footer-heading">Features</h4>
                    <ul className="footer-links">
                        <li><a href="#cost">Cost Estimation</a></li>
                        <li><a href="#bill">Bill Verification</a></li>
                        <li><a href="#providers">Provider Directory</a></li>
                        <li><a href="#schemes">Government Schemes</a></li>
                    </ul>
                </div>

                <div className="footer-section">
                    <h4 className="footer-heading">Resources</h4>
                    <ul className="footer-links">
                        <li><a href="#docs">Documentation</a></li>
                        <li><a href="#api">API Reference</a></li>
                        <li><a href="#support">Support</a></li>
                        <li><a href="#faq">FAQ</a></li>
                    </ul>
                </div>

                <div className="footer-section">
                    <h4 className="footer-heading">Legal</h4>
                    <ul className="footer-links">
                        <li><a href="#privacy">Privacy Policy</a></li>
                        <li><a href="#terms">Terms of Service</a></li>
                        <li><a href="#compliance">Compliance</a></li>
                    </ul>
                </div>
            </div>

            <div className="footer-bottom">
                <p className="footer-copyright">
                    © {currentYear} HealthClear. All rights reserved.
                </p>
                <div className="footer-social">
                    <a href="#" className="social-link" title="Twitter">🐦</a>
                    <a href="#" className="social-link" title="LinkedIn">💼</a>
                    <a href="#" className="social-link" title="GitHub">💻</a>
                </div>
            </div>
        </footer>
    );
};

export default Footer;
