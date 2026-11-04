from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from pathlib import Path
from sklearn.datasets import load_iris

# Step 1: Create FastAPI application
app = FastAPI(title="Iris Flower Prediction API")

# Step 2: Load the trained model
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "model.pkl"

model = joblib.load(MODEL_PATH)

# Step 3: Get flower category names
iris = load_iris()
target_names = iris.target_names

# Step 4: Define input data structure
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# Step 5: Create home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Iris Flower Prediction API"
    }

# Step 6: Create prediction endpoint
@app.post("/predict")
def predict(data: IrisInput):

    features = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]

    prediction = model.predict(features)

    flower_name = target_names[int(prediction[0])]

    return {
        "prediction": flower_name
    }
