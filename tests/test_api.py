
from fastapi.testclient import TestClient
from api.main import app

# Create a testing client
client = TestClient(app)


# Test 1: Check home endpoint
def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Iris Flower Prediction API"
    }


# Test 2: Check prediction endpoint
def test_prediction():
    response = client.post(
        "/predict",
        json={
            "sepal_length": 5.1,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2
        }
    )

    assert response.status_code == 200
    assert response.json()["prediction"] in [
        "setosa",
        "versicolor",
        "virginica"
    ]


# Test 3: Check invalid input
def test_invalid_input():
    response = client.post(
        "/predict",
        json={
            "sepal_length": 5.1,
            "sepal_width": 3.5
        }
    )

    assert response.status_code == 422
