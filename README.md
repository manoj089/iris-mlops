# Iris MLOps Project

An end-to-end Machine Learning Operations (MLOps) project that trains an Iris flower classification model, tracks experiments using MLflow, exposes predictions through FastAPI, and deploys the application using Docker.

## Project Overview

This project predicts the species of an Iris flower based on four input measurements:

- Sepal length
- Sepal width
- Petal length
- Petal width

The model classifies flowers into three categories:

- Setosa
- Versicolor
- Virginica

## Technologies Used

- Python 3.10
- Scikit-learn
- Pandas
- MLflow
- FastAPI
- Uvicorn
- Joblib
- Pytest
- Docker

## Project Structure

```text
iris-mlops/
├── api/
│   └── main.py
├── data/
├── models/
│   └── model.pkl
├── src/
│   └── train.py
├── tests/
│   └── test_api.py
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Features

- Machine learning model training using Scikit-learn.
- Experiment tracking using MLflow.
- Model serialization using Joblib.
- REST API development using FastAPI.
- Automated API testing using Pytest.
- Application containerization using Docker.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd iris-mlops
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Train the model

```bash
python src/train.py
```

### 4. Start the API locally

```bash
uvicorn api.main:app --reload
```

Open: http://localhost:8000/docs

### 5. Build Docker image

```bash
docker build -t iris-mlops-api .
```

### 6. Run Docker container

```bash
docker run -d -p 8000:8000 --name iris-api iris-mlops-api
```

Open: http://localhost:8000/docs

### 7. Run tests

```bash
python -m pytest -v
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/predict` | Predict Iris flower species |

## Sample Prediction Input

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

## Sample Prediction Output

```json
{
  "prediction": "setosa"
}
```

## Author

Developed as a hands-on MLOps learning project.