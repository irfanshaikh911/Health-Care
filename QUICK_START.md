# HealthClear Platform - Quick Start Guide

## 🚀 Running the Complete Platform

### Prerequisites Checklist
- [x] Python 3.9+ installed
- [x] Node.js 18+ installed
- [x] All dependencies installed
- [x] Grok API key configured (optional)
- [ ] Tesseract OCR installed (for bill verification)

---

## Step 1: Start Backend Server

```bash
cd backend
python -m app.main
```

**Expected Output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Verify**: Open http://localhost:8000/api/docs

---

## Step 2: Start Frontend Application

```bash
cd frontend-app
npm run dev
```

**Expected Output**:
```
VITE v7.3.1  ready in 613 ms
➜  Local:   http://localhost:5173/
```

**Verify**: Open http://localhost:5173

---

## Step 3: Test the Features

### 🏆 Bill Verification
1. Click "Bill Verification" tab
2. Drag & drop a hospital bill image
3. Select room category
4. Click "Verify Bill"
5. View compliance score and overcharges

**Note**: Requires Tesseract OCR installation

### 💰 Cost Estimator
1. Click "Cost Estimator" tab
2. Select procedure (e.g., Knee Replacement)
3. Set location (Pune, Koregaon Park)
4. Choose room category (PVT)
5. Adjust sliders (duration, insurance, age)
6. Click "Calculate Estimate"
7. View detailed breakdown

### 🏥 Provider Search
1. Click "Find Providers" tab
2. Select city (Pune/Mumbai)
3. Choose specialty (Cardiology, etc.)
4. Set minimum rating
5. Click "Search Providers"
6. Browse hospital cards

---

## 🧪 Run API Tests

```bash
python test_api.py
```

**Expected**: 3/4 tests passing (75%)

---

## 🔧 Troubleshooting

### Backend won't start
- Check if port 8000 is available
- Verify all dependencies installed: `pip install -r requirements.txt`
- Check Python version: `python --version`

### Frontend won't start
- Delete node_modules: `rm -rf node_modules`
- Reinstall: `npm install`
- Check Node version: `node --version`

### Bill verification not working
- Install Tesseract OCR
- Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
- Add to PATH: `C:\Program Files\Tesseract-OCR`

### AI chat returns 403
- Verify GROK_API_KEY in `.env`
- Check API key at https://console.x.ai
- Ensure no extra spaces in `.env` file

---

## 📊 Platform Status

**Backend**: ✅ Running on http://localhost:8000  
**Frontend**: ✅ Running on http://localhost:5173  
**API Docs**: http://localhost:8000/api/docs  
**Test Coverage**: 75%

---

## 🎯 Demo Checklist

- [ ] Backend server running
- [ ] Frontend application running
- [ ] Provider search working
- [ ] Cost estimator working
- [ ] Sample hospital bill ready
- [ ] Demo script prepared
- [ ] Presentation slides ready

---

**Ready to Demo!** 🎉
