# 🌸 Iris MLOps Project

An end-to-end **Machine Learning Operations (MLOps)** project that trains an Iris flower classification model, tracks experiments using MLflow, serves predictions through FastAPI, containerizes the application with Docker, and deploys it on Render.

## 🚀 Live Application

| Resource | Link |
|---|---|
| Live API | https://iris-mlops-api-gwrp.onrender.com/ |
| Swagger API Documentation | https://iris-mlops-api-gwrp.onrender.com/docs |
| GitHub Repository | https://github.com/manoj089/iris-mlops |
| Docker Hub Image | https://hub.docker.com/r/docker123emperor/iris-mlops-api |

## 📌 Project Overview

This project predicts the species of an Iris flower using four input measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The model classifies flowers into three categories:

1. Setosa
2. Versicolor
3. Virginica

## 🏗️ MLOps Architecture

```mermaid
flowchart TD
    A[Iris Dataset] --> B[Model Training]
    B --> C[MLflow Experiment Tracking]
    C --> D[Saved ML Model]
    D --> E[FastAPI Application]
    E --> F[Docker Container]
    F --> G[Docker Hub]
    G --> H[Render Deployment]
    H --> I[Live Prediction API]
    J[GitHub Actions CI] --> F
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Scikit-learn | Machine learning |
| MLflow | Experiment tracking |
| Pandas & NumPy | Data handling |
| FastAPI | API development |
| Uvicorn | ASGI server |
| Pytest | Application testing |
| Docker | Containerization |
| Docker Hub | Container image registry |
| Git & GitHub | Version control |
| GitHub Actions | CI automation |
| Render | Cloud deployment |

## 📂 Project Structure

```text
iris-mlops/
│
├── .github/
│   └── workflows/
│
├── api/
│   └── main.py
│
├── models/
│   └── model.pkl
│
├── src/
│   └── train.py
│
├── tests/
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/manoj089/iris-mlops.git
```

### 2. Navigate to the project

```bash
cd iris-mlops
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the FastAPI application

```bash
uvicorn api.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## 🔍 API Usage

### Prediction Endpoint

**Method:** POST

**Endpoint:** `/predict`

**Request Body:**

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

**Response:**

```json
{
  "prediction": "setosa"
}
```

## 🐳 Docker Deployment

Pull the Docker image:

```bash
docker pull docker123emperor/iris-mlops-api:latest
```

Run the container:

```bash
docker run -p 8000:8000 docker123emperor/iris-mlops-api:latest
```

Open:

http://localhost:8000/docs

## 🧪 Testing

The application was tested using Pytest.

```bash
pytest
```

The API was also tested through its live Swagger documentation for all three Iris flower categories.

## ☁️ Cloud Deployment

The Dockerized FastAPI application is deployed using Render.

**Live URL:** https://iris-mlops-api-gwrp.onrender.com/

**API Documentation:** https://iris-mlops-api-gwrp.onrender.com/docs

Note: The Render free instance may spin down after inactivity, causing a delay when the API is accessed again.

## 🎯 Key Features

- Iris flower classification using machine learning.
- MLflow experiment tracking.
- Model serialization and loading.
- REST API development using FastAPI.
- Automated application testing.
- Docker containerization.
- Docker Hub image publishing.
- GitHub Actions CI workflow.
- Public cloud deployment using Render.
- Live machine learning predictions.

## 👨‍💻 Author

**Manoj R**

B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/manoj089

---

⭐ If you find this project interesting, consider giving the repository a star!
