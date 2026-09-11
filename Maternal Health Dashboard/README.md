# Maternal Health SDG 3.1 Dashboard

## Tracking Maternal Health Progress Toward SDG 3.1

An AI-assisted data analysis and visualization system for analyzing maternal mortality trends, measuring progress toward **UN Sustainable Development Goal 3.1**, and predicting future maternal mortality levels.

The project combines:

* Data preprocessing
* Feature engineering
* Statistical analysis
* SDG progress analysis
* Machine learning prediction
* Model evaluation
* MongoDB
* FastAPI
* React
* Interactive data visualization

---

# 1. Project Overview

## Problem Statement

**Tracking Maternal Health Progress Toward SDG 3.1: A Global Data Analysis**

Sustainable Development Goal 3.1 aims to:

> Reduce the global maternal mortality ratio to less than 70 deaths per 100,000 live births by 2030.

This project analyzes maternal health data to understand:

* Maternal mortality trends
* Differences between countries
* Progress toward the SDG 3.1 target
* Countries with high and low maternal mortality
* Historical changes in maternal mortality
* Future maternal mortality predictions
* Whether countries are on track to reach the 2030 target

---

# 2. Main Objectives

The system is designed to:

1. Clean and preprocess maternal health data.
2. Extract useful features from the dataset.
3. Analyze maternal mortality trends.
4. Compare countries.
5. Measure progress toward SDG 3.1.
6. Identify countries at risk of missing the target.
7. Predict future maternal mortality values.
8. Evaluate machine learning predictions.
9. Store application data using MongoDB.
10. Provide REST APIs using FastAPI.
11. Display results through an interactive React dashboard.

---

# 3. Technology Stack

## Backend

* Python
* FastAPI
* Uvicorn
* Pandas
* NumPy
* Scikit-learn

## Database

* MongoDB
* PyMongo

## Machine Learning

* Scikit-learn
* Linear Regression

## Frontend

* React
* Vite
* Axios
* Recharts
* React Router

## Data Format

* CSV

---

# 4. Project Architecture

```text
Dataset
   |
   v
Data Processing
   |
   v
Feature Engineering
   |
   v
Statistical Analysis
   |
   +----------------------+
   |                      |
   v                      v
SDG Progress          ML Prediction
Analysis                  |
   |                      v
   |                 Model Evaluation
   |                      |
   +----------+-----------+
              |
              v
           MongoDB
              |
              v
           FastAPI
              |
              v
        React Dashboard
```

---

# 5. Project Structure

```text
maternal-health-sdg/
│
├── data/
│   ├── raw/
│   │   └── sdg_maternal_health.csv
│   │
│   └── processed/
│       ├── processed_data.csv
│       └── features.csv
│
├── preprocessing/
│   ├── data_processing.py
│   └── feature_engineering.py
│
├── analysis/
│   ├── analysis.py
│   └── sdg_progress.py
│
├── ml/
│   ├── prediction.py
│   └── evaluation.py
│
├── database/
│   └── mongodb.py
│
├── services/
│   └── services.py
│
├── routes/
│   ├── countries.py
│   ├── analytics.py
│   └── predictions.py
│
├── trained_models/
│   ├── mmr_prediction_model.pkl
│   └── metadata.json
│
├── backend/
│   └── app.py
│
├── frontend/
│   ├── index.html
│   ├── package.json
│   │
│   └── src/
│       ├── api.js
│       ├── App.jsx
│       ├── index.css
│       ├── main.jsx
│       │
│       └── components/
│           ├── Header.jsx
│           ├── StatCard.jsx
│           ├── CountrySelector.jsx
│           ├── TrendChart.jsx
│           ├── PredictionChart.jsx
│           └── RankingChart.jsx
│
├── requirements.txt
└── README.md
```

---

# 6. Dataset

The project uses a Sustainable Development Goals dataset containing fields such as:

```text
AreaID
AreaName
TimePeriod
Source
Sector
Subsector
Goal
Target
Indicator
Unit
SubgroupDimension
Subgroup
SubgroupOrder
DataValue
Footnote
```

The raw dataset should be placed at:

```text
data/raw/sdg_maternal_health.csv
```

The system uses fields such as:

* `AreaName` → country/area
* `TimePeriod` → year
* `Indicator` → health indicator
* `Unit` → measurement unit
* `DataValue` → indicator value

---

# 7. Data Processing

The data-processing stage performs:

* Column normalization
* Duplicate removal
* Empty-row removal
* Data type conversion
* Year extraction
* Numeric value conversion
* Invalid value removal
* Text cleaning
* Sorting

Run:

```bash
python preprocessing/data_processing.py
```

Output:

```text
data/processed/processed_data.csv
```

---

# 8. Feature Engineering

The feature-engineering stage extracts relevant maternal health indicators and creates additional features.

Examples include:

* Maternal Mortality Ratio
* Births attended by skilled health personnel
* Antenatal care
* Adolescent fertility/birth indicators
* Health expenditure indicators

Additional features include:

```text
MMR Previous Year
MMR Change
MMR Reduction Percentage
SDG Gap
SDG Gap Percentage
SDG Target Achieved
SDG Status
Rolling 3-Year MMR Average
MMR Improvement
```

The SDG 3.1 target used by the system is:

```text
MMR < 70 deaths per 100,000 live births
```

Run:

```bash
python preprocessing/feature_engineering.py
```

Output:

```text
data/processed/features.csv
```

---

# 9. Statistical Analysis

The analysis module provides:

* Overall statistics
* Country rankings
* Highest MMR countries
* Lowest MMR countries
* Global MMR trends
* Country-level MMR trends
* Correlation analysis
* SDG status summaries
* Yearly statistics

Run:

```bash
python analysis/analysis.py
```

---

# 10. SDG 3.1 Progress Analysis

The SDG analysis evaluates whether countries are moving toward the target.

## Target

```text
MMR < 70
```

## Target Year

```text
2030
```

The system calculates:

* Latest MMR
* Historical MMR reduction
* Reduction percentage
* Gap from target
* Progress score
* Estimated target year
* SDG status

Countries are classified into categories such as:

```text
Target Achieved
Near Target
At Risk
Off Track
```

Run:

```bash
python analysis/sdg_progress.py
```

---

# 11. Machine Learning

The project uses **Linear Regression** to estimate future maternal mortality.

The model uses historical year/MMR relationships to generate future predictions.

The prediction system can estimate maternal mortality up to:

```text
2030
```

The trained model is stored in:

```text
trained_models/mmr_prediction_model.pkl
```

Run model training:

```bash
python ml/prediction.py
```

---

# 12. Model Evaluation

The evaluation module calculates:

* MAE
* RMSE
* R² Score

## MAE

Mean Absolute Error measures the average absolute difference between actual and predicted values.

## RMSE

Root Mean Squared Error gives more weight to larger prediction errors.

## R²

R² measures how much of the variation in the target variable is explained by the model.

Run:

```bash
python ml/evaluation.py
```

> For a more rigorous research evaluation, a future version should use a time-based train/test split instead of evaluating only on training data.

---

# 13. MongoDB

MongoDB is used as the database layer.

The database module is:

```text
database/mongodb.py
```

Default local MongoDB configuration:

```text
mongodb://localhost:27017
```

Default database:

```text
maternal_health
```

The application also supports configuration through environment variables.

Example:

```text
MONGO_URI=mongodb://localhost:27017
MONGO_DATABASE=maternal_health
```

For MongoDB Atlas, use an appropriate Atlas connection string in `MONGO_URI`.

---

# 14. FastAPI Backend

The FastAPI application is located at:

```text
backend/app.py
```

FastAPI exposes automatic interactive API documentation, including the Swagger UI at `/docs`.

---

# 15. Running the Backend

From the project root:

```bash
python -m pip install -r requirements.txt
```

Then start FastAPI:

```bash
python -m uvicorn backend.app:app --reload
```

Uvicorn is the ASGI server used to run the FastAPI application. The `--reload` option is useful during development and should not be used for production deployment.

The backend will be available at:

```text
http://127.0.0.1:8000
```

---

# 16. Backend URLs

## API Root

```text
http://127.0.0.1:8000/
```

## Health Check

```text
http://127.0.0.1:8000/health
```

## API Information

```text
http://127.0.0.1:8000/api
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

## ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# 17. API Endpoints

## Countries

### Get all countries

```http
GET /api/countries/
```

### Get country details

```http
GET /api/countries/{country}
```

### Get country trend

```http
GET /api/countries/{country}/trend
```

### Get country SDG progress

```http
GET /api/countries/{country}/sdg-progress
```

---

## Analytics

### Dashboard overview

```http
GET /api/analytics/overview
```

### Global trends

```http
GET /api/analytics/trends
```

### Correlation analysis

```http
GET /api/analytics/correlation
```

### Country rankings

```http
GET /api/analytics/rankings
```

Example:

```http
GET /api/analytics/rankings?limit=10
```

### SDG progress

```http
GET /api/analytics/sdg-progress
```

---

## Predictions

### Country prediction

```http
GET /api/predictions/{country}
```

Example:

```http
GET /api/predictions/India
```

Specify a target year:

```http
GET /api/predictions/India?target_year=2030
```

---

# 18. React Frontend

The frontend is built using:

* React
* Vite
* Axios
* Recharts

The frontend communicates with the FastAPI backend through REST APIs.

---

# 19. Install Frontend Dependencies

Open another terminal.

Move into:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

---

# 20. Run Frontend

Run:

```bash
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173
```

---

# 21. Dashboard Features

The dashboard provides:

## Overview

Displays:

* Number of countries
* Average MMR
* SDG 3.1 target
* Number of countries achieving the target

## Global MMR Trend

Visualizes historical global maternal mortality trends.

## Country Explorer

Users can select a country and view:

* Country MMR trend
* Latest MMR
* SDG target
* MMR reduction
* SDG status

## MMR Prediction

Displays predicted maternal mortality values through 2030.

The chart also displays the SDG 3.1 target:

```text
70 deaths per 100,000 live births
```

## Country Rankings

Displays countries with the highest maternal mortality values.

---

# 22. Complete System Workflow

The complete application workflow is:

```text
CSV Dataset
     |
     v
data_processing.py
     |
     v
processed_data.csv
     |
     v
feature_engineering.py
     |
     v
features.csv
     |
     +--------------------------+
     |                          |
     v                          v
analysis.py              sdg_progress.py
     |                          |
     |                          |
     +------------+-------------+
                  |
                  v
          prediction.py
                  |
                  v
          Machine Learning
                  |
                  v
       mmr_prediction_model.pkl
                  |
                  v
            evaluation.py
                  |
                  v
              Services
                  |
                  v
              FastAPI
                  |
                  v
          React Dashboard
```

---

# 23. Running the Complete Project

## Step 1 — Install Python dependencies

From the project root:

```bash
python -m pip install -r requirements.txt
```

---

## Step 2 — Add the dataset

Place the dataset here:

```text
data/raw/sdg_maternal_health.csv
```

---

## Step 3 — Process the data

```bash
python preprocessing/data_processing.py
```

---

## Step 4 — Generate features

```bash
python preprocessing/feature_engineering.py
```

---

## Step 5 — Run analysis

```bash
python analysis/analysis.py
```

---

## Step 6 — Run SDG analysis

```bash
python analysis/sdg_progress.py
```

---

## Step 7 — Train the ML model

```bash
python ml/prediction.py
```

---

## Step 8 — Evaluate the model

```bash
python ml/evaluation.py
```

---

## Step 9 — Start MongoDB

If using local MongoDB, make sure the MongoDB service is running.

If using MongoDB Atlas, configure:

```text
MONGO_URI
```

and:

```text
MONGO_DATABASE
```

---

## Step 10 — Start FastAPI

From the project root:

```bash
python -m uvicorn backend.app:app --reload
```

FastAPI's documentation also describes running an ASGI application through Uvicorn and using reload during development.

---

## Step 11 — Start React

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start:

```bash
npm run dev
```

---

# 24. Two-Terminal Setup

### Terminal 1 — Backend

```bash
python -m uvicorn backend.app:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

### Terminal 2 — Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

# 25. Troubleshooting

## Backend does not start

Check:

```bash
python --version
```

Then reinstall dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## ModuleNotFoundError

Make sure you are running the command from the **project root**:

```text
maternal-health-sdg/
```

Correct:

```bash
python -m uvicorn backend.app:app --reload
```

---

## Frontend cannot connect to backend

Check that FastAPI is running:

```text
http://127.0.0.1:8000/docs
```

Then check the frontend API configuration in:

```text
frontend/src/api.js
```

The current backend URL is:

```text
http://127.0.0.1:8000
```

---

## No data appears

Check that:

```text
data/raw/sdg_maternal_health.csv
```

exists.

Then run:

```bash
python preprocessing/data_processing.py
```

and:

```bash
python preprocessing/feature_engineering.py
```

Check that these files were generated:

```text
data/processed/processed_data.csv
data/processed/features.csv
```

---

## MongoDB error

If MongoDB is not being used locally, configure a valid MongoDB Atlas connection through:

```text
MONGO_URI
```

The API's core data-processing and analysis files should still be checked independently if MongoDB is unavailable.

---

# 26. Important Data Consideration

The supplied Indian government SDG National Indicator Framework dataset should not automatically be described as a complete **global** dataset.

If the project is presented as a global analysis, the dataset should contain sufficiently broad international country/area coverage. Otherwise, describe the project as an analysis of the countries/areas represented in the dataset.

For a genuinely global study, an international source such as UN/WHO maternal health data can be integrated in a future version.

---

# 27. Future Improvements

Possible future improvements include:

* More advanced forecasting models
* Random Forest
* XGBoost
* Time-series forecasting
* Country comparison dashboard
* Interactive world map
* Choropleth map
* Additional maternal health indicators
* Births attended by skilled personnel analysis
* Antenatal-care analysis
* More robust model validation
* Feature importance
* SHAP explainability
* Automated data updates
* Authentication
* Cloud deployment
* Automated database synchronization
* PDF/CSV report generation

---

# 28. Project Benefits

The system helps users:

* Understand maternal mortality trends.
* Compare countries.
* Identify high-risk areas.
* Monitor progress toward SDG 3.1.
* Understand historical improvements.
* Estimate future maternal mortality.
* Identify countries that may require additional intervention.
* Explore maternal health indicators through an interactive dashboard.

---

# 29. Academic Relevance

This project demonstrates the integration of:

```text
Data Science
      +
Machine Learning
      +
Database Systems
      +
Backend Development
      +
REST APIs
      +
Frontend Development
      +
Data Visualization
      +
Sustainable Development Goals
```

It can therefore be used as a practical implementation of an SDG-focused data analytics and AI system.

---

# 30. License

This project is intended for educational and academic purposes.

Before redistributing the dataset, check the license and terms of the original data provider.

---

# 31. Project Summary

**Project Title:**

```text
Tracking Maternal Health Progress Toward SDG 3.1:
A Global Data Analysis
```

**SDG:**

```text
SDG 3 — Good Health and Well-Being
```

**Target:**

```text
SDG 3.1 — Maternal Mortality
```

**2030 Target:**

```text
Less than 70 maternal deaths
per 100,000 live births
```

**Backend:**

```text
Python + FastAPI
```

**Frontend:**

```text
React + Vite
```

**Database:**

```text
MongoDB
```

**Machine Learning:**

```text
Scikit-learn
```

**Visualization:**

```text
Recharts
```

**Data Processing:**

```text
Pandas + NumPy
```
