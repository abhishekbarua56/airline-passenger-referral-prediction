# ✈️ Airline Passenger Referral Prediction

An end-to-end Machine Learning project that predicts whether an airline passenger would recommend an airline based on their travel experience, service ratings, and written feedback.

The project integrates **Data Preprocessing, Natural Language Processing (NLP), XGBoost, FastAPI, and Docker** to deliver a deployable machine learning solution.

---

## 📌 1. Project Overview

Airline customer recommendations are valuable indicators of customer satisfaction and loyalty. This project uses historical passenger reviews and service ratings to predict whether a passenger would recommend an airline.

## Project Architecture

The following diagram illustrates the complete end-to-end workflow, from data preprocessing and model development to API deployment using FastAPI and Docker.

![Airline Passenger Referral Prediction Architecture](Airline%20Referral%20Prediction%20Pipeline.png)

**Business Objective:**  
Develop a machine learning classification system that helps airlines understand passenger recommendation behaviour and identify factors associated with customer experience.

### Key Objectives
- Analyze airline passenger reviews and ratings.
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess structured and unstructured data.
- Apply NLP techniques to passenger reviews.
- Build and evaluate classification models.
- Deploy the trained model through a REST API.
- Containerize the application using Docker.

---

## 📊 2. Dataset Overview

The dataset contains airline passenger reviews, travel information, service ratings, and recommendation labels.

**Dataset characteristics:**
- Original dataset: 131,895 rows and 17 columns.
- Records after removing blank rows: 65,947.
- Records after duplicate removal: 61,183.
- Labelled records used for supervised learning: 59,761.
- Unlabelled records: 1,422.

**Target Variable:** `recommended`

- `1` – Recommended
- `0` – Not Recommended

---

## 🛠️ 3. Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| NLP | TF-IDF, Text Preprocessing |
| API Development | FastAPI |
| API Testing | Swagger UI |
| Model Serialization | Joblib |
| Deployment | Docker |

---

## 🔍 4. Project Workflow

### 4.1 Data Understanding and Exploratory Data Analysis
- Dataset inspection and structural validation.
- Missing value and duplicate analysis.
- Distribution analysis of passenger ratings.
- Recommendation class distribution.
- Analysis of airline and traveller categories.

### 4.2 Data Cleaning
- Removal of blank records.
- Duplicate record identification and removal.
- Handling missing values.
- Preparation of labelled data for supervised learning.

### 4.3 Data Preprocessing
- Numerical feature preparation.
- Categorical feature encoding.
- Text normalization and cleaning.
- Feature transformation.

### 4.4 Natural Language Processing
- Passenger review text cleaning.
- Tokenization and stopword handling.
- TF-IDF vectorization.
- Preservation of important negation words such as "not", "no", and "never".

### 4.5 Model Development
- Supervised binary classification.
- XGBoost classifier.
- Training, validation, and test data separation.
- Classification threshold selection.

**Selected Model:** XGBoost

**Classification Threshold:** 0.55

---

## 🤖 5. Model Deployment

The trained machine learning pipeline is integrated into a FastAPI application.

The API accepts passenger information and review text, processes the input through the preprocessing pipeline, and returns a prediction with its associated probability.

### API Response Example

```json
{
  "prediction": 1,
  "result": "Recommended",
  "probability": 0.9525,
  "probability_percentage": 95.25,
  "classification_threshold": 0.55
}
```

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/predict` | Passenger referral prediction |
| GET | `/docs` | Interactive Swagger documentation |

---

## 🐳 6. Docker Deployment

The application is containerized using Docker to provide a consistent execution environment.

### Build Docker Image

```bash
docker build -t airline-referral-api:1.0 .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name airline-referral-container airline-referral-api:1.0
```

### Verify Running Container

```bash
docker ps
```

### Access Swagger UI

Open your browser:

http://localhost:8000/docs

Use the interactive Swagger interface to test the prediction endpoint.

---

## 📁 7. Repository Structure

```text
airline-passenger-referral-prediction/
│
├── main.py
├── preprocessing.py
├── airline_referral_pipeline.joblib
├── model_config.json
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

---

## ⚙️ 8. Installation and Execution

### Prerequisites
- Python 3.13
- Docker Desktop
- Git (optional)

### Run Using Docker

Clone the repository:

```bash
git clone https://github.com/abhishekbarua56/airline-passenger-referral-prediction.git
```

Navigate to the project directory:

```bash
cd airline-passenger-referral-prediction
```

Build the image:

```bash
docker build -t airline-referral-api:1.0 .
```

Start the container:

```bash
docker run -d -p 8000:8000 --name airline-referral-container airline-referral-api:1.0
```

Access the API:

http://localhost:8000/docs

---

## 📈 9. Project Highlights

- End-to-end machine learning workflow.
- Structured and unstructured data processing.
- NLP-based passenger review analysis.
- XGBoost classification.
- Custom classification threshold.
- Reusable preprocessing and prediction pipeline.
- REST API integration using FastAPI.
- Docker-based application deployment.
- Interactive API testing using Swagger UI.

---

## 🚀 10. Future Enhancements

- Cloud-based API deployment.
- Model monitoring and performance tracking.
- Automated model retraining.
- Enhanced API logging and error handling.
- CI/CD integration.
- Production-grade API authentication.

---

## 👨‍💻 Author

**Abhishek Ranjit Barua**

Data Science | Machine Learning | Python | SQL | NLP | FastAPI | Docker

GitHub: https://github.com/abhishekbarua56

---

*This project demonstrates the integration of machine learning, NLP, API development, and containerization into an end-to-end predictive application.*
