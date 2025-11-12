# Quick Start Guide - Heart Disease Prediction

## 🚀 Quick Start (5 minutes)

### Step 1: Install Dependencies

```bash
cd /home/ritik/Desktop/Heart-Disease-Prediction
pip install -r requirements.txt
```

### Step 2: Run the API Server

```bash
python app.py
```

Or with reload enabled:

```bash
uvicorn app:app --reload
```

You should see:
```
✓ Model and scaler loaded successfully
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 3: Make a Prediction

Open another terminal and run:

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 63,
    "sex": 1,
    "cp": 1,
    "trestbps": 145,
    "chol": 233,
    "fbs": 1,
    "restecg": 0,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 2.3,
    "slope": 3,
    "ca": 0,
    "thal": 6
  }'
```

**Response:**
```json
{
  "prediction": 0,
  "probability": 0.27,
  "message": "No Heart Disease Detected"
}
```

### Step 4: View Interactive Documentation

Visit: **http://localhost:8000/docs**

Here you can:
- See all available endpoints
- Test endpoints directly in the browser
- View request/response schemas

## 📊 What's Included

| File | Purpose |
|------|---------|
| `heart.csv` | UCI Heart Disease Dataset (297 samples) |
| `data_prep.ipynb` | Data exploration & preprocessing notebook |
| `model_training.py` | Train LogisticRegression model |
| `app.py` | FastAPI application |
| `model.pkl` | Pre-trained model (ready to use) |
| `scaler.pkl` | Feature scaler (ready to use) |
| `requirements.txt` | All dependencies |
| `README.md` | Full documentation |

## 📈 Model Performance

- **Accuracy:** 83.33%
- **Precision (Disease):** 85%
- **Recall (Disease):** 79%
- **F1-Score (Disease):** 81%

## 🔗 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/predict` | POST | Single prediction |
| `/predict-batch` | POST | Multiple predictions |
| `/docs` | GET | Interactive API docs (Swagger UI) |
| `/redoc` | GET | Alternative docs (ReDoc) |

## 📝 Example Predictions

### Example 1: Low Risk Patient
```json
{
  "age": 45,
  "sex": 0,
  "cp": 1,
  "trestbps": 130,
  "chol": 200,
  "fbs": 0,
  "restecg": 0,
  "thalach": 180,
  "exang": 0,
  "oldpeak": 0.0,
  "slope": 1,
  "ca": 0,
  "thal": 3
}
```
**Result:** ✅ No Heart Disease Detected (Low Probability)

### Example 2: High Risk Patient
```json
{
  "age": 70,
  "sex": 1,
  "cp": 3,
  "trestbps": 180,
  "chol": 350,
  "fbs": 1,
  "restecg": 2,
  "thalach": 90,
  "exang": 1,
  "oldpeak": 5.0,
  "slope": 2,
  "ca": 3,
  "thal": 7
}
```
**Result:** ⚠️ Risk of Heart Disease Detected (High Probability)

## 🔧 Troubleshooting

### Port 8000 already in use?
```bash
uvicorn app:app --port 8001
```

### Missing dependencies?
```bash
pip install --upgrade scikit-learn fastapi uvicorn
```

### Model not found?
Ensure `model.pkl` and `scaler.pkl` exist in the project directory.

## 📚 Next Steps

1. **Explore the Model:** Open `data_prep.ipynb` to understand data preprocessing
2. **Review Training:** Check `model_training.py` for the training pipeline
3. **Integrate:** Use the API in your frontend application
4. **Improve:** Try different models or hyperparameters

## 🎓 Educational Resources

The project demonstrates:
- ✅ Data preprocessing and feature engineering
- ✅ Machine learning model training
- ✅ Model serialization (pickle/joblib)
- ✅ REST API development with FastAPI
- ✅ Proper project structure and documentation

## 📞 Support

For full documentation, see `README.md`

---

**Ready to go!** Start the server and visit http://localhost:8000/docs 🎉
