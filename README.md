# Diabetes Prediction API Using FastAPI

## Project Overview

This project serves a trained diabetes classification model as a REST API using FastAPI. It continues Assignment 1, where three Scikit-learn classification algorithms were trained and evaluated.

## Deployed Model

Random Forest was selected for deployment based on its performance in Assignment 1, where it tied with Decision Tree.

| Metric | Score |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |

The saved Joblib model contains both the fitted Min-Max scaler and the trained Random Forest classifier. The model was trained using a SMOTE-balanced training dataset.

## Installation

1. Clone the repository:

    `git clone https://github.com/Khizar515/MLOPs-assignment2.git`

2. Open the project directory:

    `cd MLOPs-assignment2`

3. Create a virtual environment:

    `python3 -m venv .venv`

4. Activate the environment:

    `source .venv/bin/activate`

5. Install dependencies:

    `pip install -r requirements.txt`

6. Start the API:

    `uvicorn app.main:app --reload`

The API runs at http://127.0.0.1:8000.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | API health and model availability |
| GET | /model | Deployed model information |
| POST | /predict | Diabetes prediction |

## Input Validation and Error Handling

Pydantic validates all 15 required input features, their data types and value constraints.

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 422 | Invalid or missing input |
| 500 | Prediction failure |
| 503 | Model unavailable |

## Testing Using curl

All endpoints were tested manually using curl commands from the terminal while the FastAPI server was running.

### Test 1: Welcome Endpoint

```bash
curl -i http://127.0.0.1:8000/
```

Result: HTTP 200 OK — Welcome message returned successfully.

### Test 2: Health Check

```bash
curl -i http://127.0.0.1:8000/health
```

Result: HTTP 200 OK — API is healthy and the model is loaded.

### Test 3: Model Information

```bash
curl -i http://127.0.0.1:8000/model
```

Result: HTTP 200 OK — Model information, evaluation metrics, preprocessing details and input features returned successfully.

### Test 4: Valid Prediction

```bash
curl -i -X POST http://127.0.0.1:8000/predict \
-H "Content-Type: application/json" \
-d @tests/patient.json
```

Response:

```json
{
    "model_name": "Random Forest",
    "predicted_class": 0,
    "prediction": "Non-diabetic"
}
```

Result: HTTP 200 OK.

### Test 5: Invalid Input Value

```bash
sed 's/"age": 57/"age": -5/' tests/patient.json | \
curl -i -X POST http://127.0.0.1:8000/predict \
-H "Content-Type: application/json" \
-d @-
```

Result: HTTP 422 Unprocessable Content — Negative age rejected successfully.

### Test 6: Missing Required Field

```bash
sed '/"age": 57,/d' tests/patient.json | \
curl -i -X POST http://127.0.0.1:8000/predict \
-H "Content-Type: application/json" \
-d @-
```

Result: HTTP 422 Unprocessable Content — Missing age field detected successfully.

### Test Results Summary

| Test Case | Expected Status | Actual Status | Result |
|---|---:|---:|---|
| Welcome endpoint | 200 | 200 | Passed |
| Health check | 200 | 200 | Passed |
| Model information | 200 | 200 | Passed |
| Valid prediction | 200 | 200 | Passed |
| Invalid input | 422 | 422 | Passed |
| Missing required field | 422 | 422 | Passed |

All six test cases passed successfully.

## Assignment 1

Original model training repository:
https://github.com/Khizar515/MLOPs-assignment1

## Conclusion

The Random Forest classification model is deployed as a REST API with input validation, error handling, model information and JSON prediction responses.

This project uses synthetic data for educational purposes and is not intended for clinical diagnosis.