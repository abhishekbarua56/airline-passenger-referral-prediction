# ✈️ Airline Passenger Referral Prediction

An end-to-end Machine Learning project that predicts whether an airline passenger would recommend an airline based on their travel experience, service ratings, and written feedback.

The project integrates **Data Preprocessing, Exploratory Data Analysis (EDA), Natural Language Processing (NLP), XGBoost, FastAPI, and Docker** to deliver a deployable machine learning solution.

---

## 📌 1. Project Overview

Airline customer recommendations are valuable indicators of customer satisfaction and loyalty. This project leverages historical passenger reviews, travel information, and service ratings to predict whether a passenger would recommend an airline.

**Business Objective:**

Develop a machine learning classification system that helps airlines understand passenger recommendation behaviour and identify factors associated with customer experience.

### Key Objectives

- Analyze airline passenger reviews and service ratings.
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess structured and unstructured data.
- Apply NLP techniques to passenger reviews.
- Develop and evaluate classification models.
- Optimize the classification threshold.
- Deploy the trained model through a REST API.
- Containerize the application using Docker.

---

## 🏗️ 2. Project Architecture

The following architecture illustrates the complete end-to-end workflow, from raw data processing and model development to API deployment.

![Airline Passenger Referral Prediction Architecture](Airline%20Referral%20Prediction%20Pipeline.png)

---

## 📊 3. Dataset Overview

The dataset contains airline passenger reviews, travel information, service ratings, and recommendation labels.

### Dataset Characteristics

| Description | Records |
|---|---:|
| Original dataset | 131,895 |
| After removing blank rows | 65,947 |
| After duplicate removal | 61,183 |
| Labelled records used for supervised learning | 59,761 |
| Unlabelled records | 1,422 |

**Target Variable:** `recommended`

- `1` – Recommended
- `0` – Not Recommended

The labelled records were used for supervised machine learning model development.

---

## 🛠️ 4. Technologies and Tools

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| Natural Language Processing | TF-IDF, Text Preprocessing |
| API Development | FastAPI |
| API Testing | Swagger UI |
| Model Serialization | Joblib |
| Deployment | Docker |
| Version Control | Git, GitHub |

---

## 🔍 5. Project Workflow

### 5.1 Data Understanding and Exploratory Data Analysis

- Dataset inspection and structural validation.
- Missing value and duplicate analysis.
- Distribution analysis of passenger ratings.
- Recommendation class distribution analysis.
- Analysis of airline and traveller categories.

### 5.2 Data Cleaning

- Removal of blank records.
- Duplicate record identification and removal.
- Handling missing values.
- Preparation of labelled data for supervised learning.

### 5.3 Data Preprocessing

- Numerical feature preparation.
- Categorical feature encoding.
- Text normalization and cleaning.
- Feature transformation.
- Preparation of structured and unstructured features.

### 5.4 Natural Language Processing (NLP)

- Passenger review text cleaning.
- Tokenization and stopword handling.
- TF-IDF vectorization.
- Preservation of important negation words such as `not`, `no`, and `never`.

### 5.5 Model Development

- Supervised binary classification.
- XGBoost classifier implementation.
- Training, validation, and test data separation.
- Classification threshold selection.

**Selected Model:** XGBoost

**Classification Threshold:** 0.55

---

## 🤖 6. Model Deployment Using FastAPI

The trained machine learning pipeline is integrated into a FastAPI application to enable passenger referral predictions through a REST API.

The API accepts passenger information, service ratings, and review text, processes the input through the reusable preprocessing pipeline, and returns the predicted recommendation class along with its associated probability.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/predict` | Passenger referral prediction |
| GET | `/docs` | Interactive Swagger API documentation |

### API Response Example

The following is an actual successful response from the deployed API:

```json
{
  "prediction": 1,
  "result": "Recommended",
  "probability": 0.9413,
  "probability_percentage": 94.13,
  "classification_threshold": 0.55
}
```

**Prediction:** Recommended

**Prediction Probability:** 94.13%

**Classification Threshold:** 0.55

---

## 📸 7. API Deployment Screenshots

The following screenshots demonstrate the API documentation, request structure, and successful prediction response.

### 7.1 FastAPI Swagger UI – API Documentation

![FastAPI Swagger UI Documentation](https://github.com/user-attachments/assets/6c6a20a6-ee10-4bbd-99ed-210330f9e828)

### 7.2 API Request – Input JSON & cURL Command

![API Request Input JSON and cURL Command](https://github.com/user-attachments/assets/8f9164f0-e33b-416b-8847-a357c66e1ab0)

### 7.3 API Response – Prediction Result & Probability

![API Prediction Response](https://github.com/user-attachments/assets/5b18cc58-3964-49dd-96ec-c0c76b614941)

---

## 🐳 8. Docker Deployment

The FastAPI application is containerized using Docker to provide a consistent and portable execution environment.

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

Open the following URL in your browser:

`http://localhost:8000/docs`

Use the interactive Swagger interface to test the passenger referral prediction endpoint.

---

## 📁 9. Repository Structure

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
├── Airline Referral Prediction Pipeline.png
└── README.md
```

---

## ⚙️ 10. Installation and Execution

### Prerequisites

- Git
- Docker Desktop

### Step 1: Clone the Repository

```bash
git clone https://github.com/abhishekbarua56/airline-passenger-referral-prediction.git
```

### Step 2: Navigate to the Project Directory

```bash
cd airline-passenger-referral-prediction
```

### Step 3: Build the Docker Image

```bash
docker build -t airline-referral-api:1.0 .
```

### Step 4: Start the Container

```bash
docker run -d -p 8000:8000 --name airline-referral-container airline-referral-api:1.0
```

### Step 5: Access the API

Open:

`http://localhost:8000/docs`

The API is now available for testing through the Swagger interface.

---

## 📈 11. Project Highlights

- End-to-end machine learning development workflow.
- Structured and unstructured data processing.
- NLP-based passenger review analysis.
- TF-IDF feature extraction.
- XGBoost binary classification.
- Custom classification threshold selection.
- Reusable preprocessing and prediction pipeline.
- REST API integration using FastAPI.
- Docker-based application containerization.
- Interactive API testing using Swagger UI.

---

## 🚀 12. Future Enhancements

- Cloud-based API deployment.
- Model monitoring and performance tracking.
- Automated model retraining.
- Enhanced API logging and error handling.
- CI/CD pipeline integration.
- Production-grade API authentication.

---

## 👨‍💻 13. Author

**Abhishek Ranjit Barua**

Data Science | Machine Learning | Python | SQL | NLP | FastAPI | Docker

**GitHub:** [github.com/abhishekbarua56](https://github.com/abhishekbarua56)

---

*This project demonstrates the practical integration of machine learning, natural language processing, API development, and containerization into an end-to-end predictive application.*
