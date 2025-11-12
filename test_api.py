"""
Example usage of the Heart Disease Prediction API.

This file demonstrates various ways to interact with the prediction API.
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"


def test_health():
    """Test the health check endpoint."""
    print("\n" + "="*60)
    print("Testing Health Check Endpoint")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_root():
    """Test the root endpoint."""
    print("\n" + "="*60)
    print("Testing Root Endpoint")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_single_prediction_low_risk():
    """Test single prediction with low-risk patient."""
    print("\n" + "="*60)
    print("Single Prediction - LOW RISK Patient")
    print("="*60)
    
    patient_data = {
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
    
    response = requests.post(f"{BASE_URL}/predict", json=patient_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_single_prediction_high_risk():
    """Test single prediction with high-risk patient."""
    print("\n" + "="*60)
    print("Single Prediction - HIGH RISK Patient")
    print("="*60)
    
    patient_data = {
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
    
    response = requests.post(f"{BASE_URL}/predict", json=patient_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_batch_prediction():
    """Test batch prediction with multiple patients."""
    print("\n" + "="*60)
    print("Batch Prediction - Multiple Patients")
    print("="*60)
    
    patients_data = [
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
        },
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
        },
        {
            "age": 55,
            "sex": 1,
            "cp": 2,
            "trestbps": 160,
            "chol": 286,
            "fbs": 0,
            "restecg": 1,
            "thalach": 120,
            "exang": 1,
            "oldpeak": 3.0,
            "slope": 2,
            "ca": 2,
            "thal": 7
        }
    ]
    
    response = requests.post(f"{BASE_URL}/predict-batch", json=patients_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def main():
    """Run all tests."""
    print("\n" + "="*60)
    print("Heart Disease Prediction API - Test Suite")
    print("="*60)
    print("\nNote: Ensure the API server is running:")
    print("  python app.py")
    print("  or")
    print("  uvicorn app:app --reload")
    
    try:
        # Test all endpoints
        test_health()
        test_root()
        test_single_prediction_low_risk()
        test_single_prediction_high_risk()
        test_batch_prediction()
        
        print("\n" + "="*60)
        print("✅ All tests completed successfully!")
        print("="*60)
        
    except requests.exceptions.ConnectionError:
        print("\n" + "="*60)
        print("❌ Error: Could not connect to API")
        print("Please ensure the server is running:")
        print("  python app.py")
        print("="*60)
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")


if __name__ == "__main__":
    main()
