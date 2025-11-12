# copilot-instructions.md - Heart Disease Prediction Project

This file provides comprehensive guidelines for the GitHub Copilot AI assistant to ensure code generation is consistent, aligned with the project's goals, and uses the correct technologies and standards.

## 1. Project Overview and Goal

**Project Name:** Heart Disease Prediction System (ML Model and API)

**Goal:** To build a reliable Machine Learning model to predict the presence of heart disease (binary classification) and expose this model via a simple REST API for integration.

**Input Dataset:** The project will use the UCI Heart Disease Dataset (or a similar standard dataset), featuring clinical attributes like age, sex, cp (chest pain type), trestbps (resting blood pressure), chol (cholesterol), thalach (max heart rate), etc.

**Target Variable:** target (0 = No Disease, 1 = Presence of Disease).

## 2. Technology Stack

- **Primary Language:** Python 3.10+
- **Data Analysis & ML:** pandas, numpy, matplotlib, seaborn
- **Machine Learning:** scikit-learn (sklearn). Prioritize: LogisticRegression, RandomForestClassifier, or GradientBoostingClassifier.
- **API Framework:** Flask or FastAPI (Prefer FastAPI for modern, high-performance, and standardized code).
- **Serialization:** Model must be saved using pickle or joblib.
- **Data Structures:** Prefer standard Python types and NumPy arrays/Pandas DataFrames for ML tasks.

## 3. Development Stages & Guidance

Copilot should focus on generating code for the following stages sequentially:

### Stage A: Data Preprocessing and EDA (data_prep.ipynb or preprocessing.py)

- **Loading:** Assume the dataset (heart.csv or similar) is in the root directory.
- **Initial Checks:** Generate code for checking missing values, data types, and unique values for categorical features.
- **Encoding:** Use One-Hot Encoding (or pd.get_dummies()) for nominal categorical features (like cp, restecg, thal) and map binary features (like sex, exang, fbs) to 0/1.
- **Scaling:** Use StandardScaler from sklearn.preprocessing on all numerical/continuous features (age, trestbps, chol, thalach, oldpeak).
- **Splitting:** Split the processed data into X_train, X_test, y_train, y_test using train_test_split with a random_state=42.

### Stage B: Model Training and Evaluation (model_training.py)

- **Model Selection:** Start with LogisticRegression. If asked to compare, include RandomForestClassifier.
- **Training:** Train the selected model using the training data (X_train, y_train).
- **Evaluation:**
  - Calculate Accuracy on the test set.
  - Print the Classification Report (precision, recall, f1-score).
  - Generate and display the Confusion Matrix (using sns.heatmap).
- **Serialization:** Save the trained model and the scaler object (from Step A.4) to the root directory as model.pkl and scaler.pkl.

### Stage C: API Development (app.py or main.py)

- **Framework:** Use FastAPI.
- **Setup:** Create an endpoint to load the saved model.pkl and scaler.pkl upon application startup.
- **Data Schema:** Define a pydantic model (e.g., HeartData) that strictly matches the expected 13 input features (e.g., age: int, sex: int, cp: int, etc.).
- **Prediction Endpoint:** Create a POST endpoint (e.g., /predict) that:
  - Accepts the HeartData Pydantic model.
  - Converts the input data into a NumPy array.
  - Applies the loaded scaler to the input data.
  - Uses the loaded model to make a prediction.
  - Returns a JSON response containing the Prediction (0 or 1) and a clear Message (e.g., "No Heart Disease Detected" or "Risk of Heart Disease Detected").

## 4. Coding Standards and Style

- **Docstrings:** All major functions and classes must include Google-style docstrings.
- **Imports:** Keep imports clean and organized (standard libraries first, then third-party libraries, then local modules).
- **Variable Naming:** Use snake_case for all variable and function names.
- **Comments:** Use comments sparingly to explain why something is done, not what is being done (unless the logic is complex).
- **Type Hinting:** Use standard Python type hints for all function arguments and return values.

## 5. File Structure

Assume the following project structure. Copilot should place generated code in the relevant files:

```
/heart-disease-prediction
|-- .github/
|   |-- copilot-instructions.md  <-- This file
|-- heart.csv                    <-- Data file
|-- data_prep.ipynb              <-- Exploratory Data Analysis (EDA) & Preprocessing
|-- model_training.py            <-- Model training, evaluation, and serialization
|-- app.py                        <-- FastAPI application
|-- model.pkl                     <-- Saved trained model (generated)
|-- scaler.pkl                    <-- Saved scaler object (generated)
|-- requirements.txt              <-- Dependencies list (to be generated first)
```
