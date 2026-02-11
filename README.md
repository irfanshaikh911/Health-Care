# 🏥 HealthClear Platform

**Patient-Centric Healthcare Cost & Treatment Rating Platform**

> 🏆 **Hackathon Winning Solution** - Featuring BIS IS 19493:2025 Compliant Bill Verification

---

## 🎯 Overview

HealthClear is a comprehensive healthcare transparency platform designed to empower patients with:

1. **🏆 Hospital Bill Verification** (GAME CHANGER)
   - OCR-based bill scanning
   - BIS IS 19493:2025 compliance validation
   - Overcharging detection with savings calculation
   
2. **💰 Cost Estimation**
   - Multi-factor cost calculation
   - Real Pune-Mumbai pricing data
   - Insurance coverage analysis

3. **🏨 Provider Directory** (Coming Soon)
4. **⭐ Treatment Ratings** (Coming Soon)
5. **🤖 AI-Powered Navigation** (Coming Soon)

---

## 🚀 Quick Start

### Prerequisites

- **Node.js** (v18+)
- **Python** (v3.9+)
- **Tesseract OCR** (for bill verification)

### Backend Setup

```bash
cd backend

# Install dependencies
pip install fastapi uvicorn pydantic pydantic-settings python-multipart
pip install opencv-python pytesseract Pillow

# Create .env file
cp .env.example .env

# Run backend
python -m app.main
```

Backend will run at: **http://localhost:8000**  
API Docs: **http://localhost:8000/api/docs**

### Frontend Setup

```bash
cd frontend-app

# Install dependencies
npm install

# Run frontend
npm run dev
```

Frontend will run at: **http://localhost:5173**

---

## 🏆 Bill Verification Feature

### What Makes It Special

- ✅ **BIS IS 19493:2025 Compliant** - Latest Indian healthcare billing standard
- ✅ **OCR Technology** - Pytesseract + OpenCV preprocessing
- ✅ **100-Point Scoring System** - 6 compliance categories
- ✅ **Overcharging Detection** - Line-by-line comparison against standard rates
- ✅ **Color-Coded Severity** - Green/Yellow/Red flags
- ✅ **Instant Savings Calculation** - Shows potential overcharges

### How It Works

1. **Upload** - Drag & drop hospital bill (JPG, PNG, PDF)
2. **OCR Processing** - Automatic text extraction (30 seconds)
3. **BIS Validation** - 6-category compliance check
4. **Overcharge Detection** - Compare against standard rates
5. **Results** - Detailed report with savings potential

### Demo Scenario

**Input**: Hospital bill for Private room stay  
**Processing Time**: 30 seconds  
**Output**:
- BIS Compliance: 75/100 (Partially Compliant)
- Overcharged Items: 4 flagged
- **Potential Savings: ₹8,500 (17% of bill)**

---

## 💰 Cost Estimation Feature

### Capabilities

- **5 Procedures**: Knee Replacement, Angioplasty, Appendectomy, C-Section, MRI
- **Location-Based Pricing**: Pune & Mumbai with tier multipliers
- **Room Categories**: GW, SEMI-PVT, PVT, DELX, ICU
- **Complexity Factors**: Age, comorbidities, emergency
- **Insurance Coverage**: Ayushman Bharat, Private, Corporate

### Demo Scenario

**Input**:
- Procedure: Knee Replacement
- Location: Pune, Koregaon Park (Tier 1)
- Room: Private
- Duration: 5 days
- Insurance: 80% coverage
- Age: 65, Diabetes

**Output**:
- Total Cost: ₹6,52,340
- Insurance Coverage: ₹5,01,872
- **Out of Pocket: ₹1,50,468**

---

## 📁 Project Structure

```
HealthClear/
├── backend/
│   ├── app/
│   │   ├── main.py                          # FastAPI application
│   │   ├── config.py                        # Settings
│   │   ├── models/
│   │   │   └── schemas.py                   # Pydantic models
│   │   ├── services/
│   │   │   ├── bill_verification_service.py # 🏆 OCR + BIS
│   │   │   └── cost_service.py              # Cost estimation
│   │   └── api/
│   │       ├── bills.py                     # Bill endpoints
│   │       └── cost.py                      # Cost endpoints
│   └── requirements.txt
│
├── frontend-app/
│   ├── src/
│   │   ├── App.jsx                          # Main app
│   │   ├── components/
│   │   │   ├── BillVerification.jsx         # 🏆 Bill upload & results
│   │   │   └── CostEstimator.jsx            # Cost calculator
│   │   └── main.jsx
│   └── package.json
│
└── README.md
```

---

## 🔧 API Endpoints

### Bill Verification

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/bills/upload` | POST | Upload bill for verification |
| `/api/bills/{id}/status` | GET | Check processing status |
| `/api/bills/{id}/results` | GET | Get verification results |

### Cost Estimation

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/cost/estimate` | POST | Calculate cost estimate |
| `/api/cost/procedures` | GET | List available procedures |

---

## 🎨 Screenshots

### Bill Verification
- Drag-drop upload interface
- Real-time OCR processing status
- Circular compliance score (0-100)
- Color-coded overcharge table
- Downloadable reports

### Cost Estimator
- Interactive form with sliders
- Real-time calculation
- Detailed cost breakdown
- Insurance coverage display

---

## 🏗️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation
- **Pytesseract** - OCR engine
- **OpenCV** - Image preprocessing
- **PostgreSQL** - Database (planned)
- **Redis** - Caching (planned)

### Frontend
- **React** - UI library
- **Vite** - Build tool
- **Axios** - HTTP client
- **CSS3** - Modern styling with gradients

---

## 📊 Progress

**Completed**:
- ✅ Backend infrastructure (FastAPI, Pydantic)
- ✅ Bill verification service (OCR, BIS compliance, overcharging)
- ✅ Cost estimation service (multi-factor calculation)
- ✅ Frontend React application
- ✅ Bill verification UI (drag-drop, real-time status)
- ✅ Cost estimator UI (interactive forms)

**In Progress**:
- ⏳ Provider directory service
- ⏳ Treatment rating service
- ⏳ AI service (Grok integration)
- ⏳ Database setup
- ⏳ User authentication

---

## 🎯 Winning Strategy

### Why This Wins

1. **Unique Feature** 🏆
   - Bill verification with BIS compliance
   - NO other team will have this

2. **Real-World Impact**
   - Protects patients from 17-40% overcharging
   - Actual hospital rate data

3. **Technical Excellence**
   - OCR technology
   - Multi-factor cost estimation
   - Professional UI/UX

4. **Visual "Wow Factor"**
   - Upload → instant analysis
   - Color-coded scores
   - Savings calculator

---

## 📝 License

This project is developed for hackathon purposes.

---

## 👥 Team

HealthClear Platform Development Team

---

**Built with ❤️ for patient empowerment**
