
import mlflow
import mlflow.sklearn
import joblib

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Step 1: Load the Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# Step 2: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Step 3: Start MLflow experiment
mlflow.set_experiment("iris-classification")

with mlflow.start_run():

    # Step 4: Create the model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    # Step 5: Train the model
    model.fit(X_train, y_train)

    # Step 6: Make predictions
    predictions = model.predict(X_test)

    # Step 7: Calculate accuracy
    accuracy = accuracy_score(y_test, predictions)

    # Step 8: Track parameters and metrics
    mlflow.log_param("n_estimators", 100)
    mlflow.log_metric("accuracy", accuracy)

    # Step 9: Save the model
    joblib.dump(model, "models/model.pkl")

    # Step 10: Log model to MLflow
    mlflow.sklearn.log_model(
        model,
        "model",
        skops_trusted_types=["sklearn.tree._tree.Tree"]
    )

    print(f"Model accuracy: {accuracy:.2f}")
