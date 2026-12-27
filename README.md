# Maternal Health SDG 3.1 Dashboard

An **enterprise-grade AI analytics, forecasting, and data visualization platform** designed to monitor and predict maternal mortality trends worldwide.

The platform supports progress tracking toward **United Nations Sustainable Development Goal 3.1 (SDG 3.1)**, which aims to reduce the global maternal mortality ratio (MMR) to **less than 70 deaths per 100,000 live births by 2030**.

The system processes multi-dimensional maternal health datasets, performs data engineering and feature extraction, evaluates historical progress, and uses machine learning to forecast future maternal mortality trends through 2030.

---

## 🎯 Objectives

* Monitor global maternal mortality trends.
* Measure country-level progress toward the SDG 3.1 target.
* Identify countries and regions that require greater attention.
* Analyze historical maternal mortality patterns.
* Forecast maternal mortality levels through 2030.
* Provide data-driven insights for researchers, policymakers, and public health decision-makers.

---

## ✨ Key Features

### 🧹 Data Engineering & Cleaning

Automatically processes raw multi-source maternal health datasets by:

* Normalizing data formats.
* Handling missing and inconsistent values.
* Cleaning and transforming raw datasets.
* Producing structured analytical datasets.

### ⚙️ Feature Engineering

Computes important maternal-health analytical metrics, including:

* Historical MMR reduction percentage.
* Annual gap-to-target.
* Rolling 3-year MMR averages.
* SDG 3.1 progress scores.
* Historical trend indicators.

### 🎯 SDG 3.1 Progress Analysis

Evaluates country-level performance against the **2030 MMR target of <70 deaths per 100,000 live births**.

Countries are classified into operational categories:

| Category               | Description                                                 |
| ---------------------- | ----------------------------------------------------------- |
| 🟢 **Target Achieved** | MMR is below the SDG 3.1 target                             |
| 🟡 **Near Target**     | Country is approaching the target                           |
| 🟠 **At Risk**         | Progress indicates potential difficulty reaching the target |
| 🔴 **Off Track**       | Country remains significantly above the target              |

### 🤖 Machine Learning Forecasting

Uses statistical and machine-learning regression models to forecast country-level maternal mortality trends through **2030**.

The system evaluates model performance using:

* **MAE** — Mean Absolute Error
* **RMSE** — Root Mean Squared Error
* **R²** — Coefficient of Determination

Forecasts can be used to estimate whether countries are likely to reach the SDG 3.1 target by 2030.

### 🔌 RESTful API

Provides backend REST APIs for:

* Raw maternal health data.
* Statistical rankings.
* Analytical summaries.
* Country-level information.
* SDG 3.1 progress indicators.
* Machine-learning predictions.

### 📊 Interactive Dashboard

Provides a responsive web interface featuring:

* Global maternal mortality statistics.
* Interactive charts.
* Country rankings.
* SDG 3.1 target indicators.
* Progress-status classifications.
* Historical trend analysis.
* Forecast visualizations.
* Individual country exploration.

---

## 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │  Maternal Health    │
                    │      Datasets       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Data Engineering &  │
                    │     Cleaning        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Feature Engineering │
                    │ & Progress Metrics  │
                    └──────────┬──────────┘
                               │
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
       ┌──────────────────┐        ┌──────────────────┐
       │ SDG 3.1 Analysis │        │ ML Forecasting   │
       │                  │        │                  │
       │ Target Status    │        │ Regression       │
       │ Progress Score   │        │ 2030 Forecast    │
       │ Rankings         │        │ Model Evaluation │
       └────────┬─────────┘        └────────┬─────────┘
                │                           │
                └─────────────┬─────────────┘
                              ▼
                    ┌─────────────────────┐
                    │    RESTful API      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Interactive Web     │
                    │     Dashboard       │
                    └─────────────────────┘
```

---

## 🧠 Analytics Pipeline

```text
Raw Data
   ↓
Data Validation
   ↓
Data Cleaning
   ↓
Data Normalization
   ↓
Feature Engineering
   ↓
Historical Analysis
   ↓
SDG 3.1 Progress Scoring
   ↓
Country Classification
   ↓
ML Model Training
   ↓
Model Evaluation
   ↓
2030 Forecasting
   ↓
API
   ↓
Interactive Dashboard
```

---

## 📈 Core Analytical Metrics

### Maternal Mortality Ratio

The primary indicator is:

**MMR = Maternal deaths per 100,000 live births**

The system compares historical and predicted MMR values against:

```text
SDG 3.1 Target
< 70 deaths per 100,000 live births
by 2030
```

### Gap to Target

Measures the distance between the current/predicted MMR and the SDG 3.1 target.

### Historical Reduction

Measures the percentage reduction in MMR over the available historical period.

### Rolling Average

A **3-year rolling average** is used to smooth short-term fluctuations and identify longer-term trends.

### Progress Score

Combines relevant historical indicators to provide an overall measure of progress toward the 2030 target.

---

## 🤖 Machine Learning

The forecasting component trains regression models on historical maternal mortality data.

The pipeline includes:

```text
Historical Data
      ↓
Feature Preparation
      ↓
Train/Test Split
      ↓
Model Training
      ↓
Model Evaluation
      ↓
Best Model Selection
      ↓
Future Forecast
      ↓
2030 SDG Target Comparison
```

### Evaluation Metrics

| Metric   | Purpose                                                     |
| -------- | ----------------------------------------------------------- |
| **MAE**  | Measures average prediction error                           |
| **RMSE** | Penalizes larger prediction errors                          |
| **R²**   | Measures how well the model explains the observed variation |

---

## 🌍 Dashboard Components

The final dashboard provides several analytical views:

### Global Overview

* Global MMR trends.
* Overall SDG 3.1 progress.
* Countries achieving the target.
* Countries furthest from the target.

### Country Rankings

Countries can be ranked according to:

* Current MMR.
* Historical improvement.
* Progress score.
* Gap to target.
* Predicted 2030 MMR.

### Country Explorer

Users can select an individual country and view:

* Historical MMR.
* Trend analysis.
* Progress metrics.
* SDG 3.1 classification.
* Forecast through 2030.
* Predicted target status.

### Forecast Analysis

Visualizes:

```text
Historical MMR ──────────────► Forecast MMR
                                  │
                                  ▼
                         2030 SDG 3.1 Target
                               < 70
```

---

## 🛠️ Technology Stack

### Data & Analytics

* Python
* Pandas
* NumPy
* Scikit-learn
* Statistical analysis

### Backend

* Python
* RESTful APIs
* Flask / FastAPI

### Frontend

* HTML
* CSS
* JavaScript
* Interactive visualization libraries

### IBM Technologies

* **IBM Cloud**
* **IBM Cloud Object Storage**
* **IBM Watson Studio**
* **IBM Watson Machine Learning**
* **watsonx.governance**
* **IBM Bob**

### Development

* IBM Bob
* Git
* GitHub

---

## ☁️ IBM Cloud Integration

IBM Cloud provides the infrastructure for the project's data and machine-learning workflow.

```text
                 IBM Cloud
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
 Object Storage  Watson Studio  Watson ML
        │            │            │
        │            │            │
      Dataset    Analysis       Models
        │            │            │
        └────────────┴────────────┘
                     │
                     ▼
              Final Analytics
```

### IBM Bob

IBM Bob is used as the primary AI-assisted development environment for:

* Project scaffolding.
* Code generation.
* Data-processing implementation.
* ML pipeline development.
* API development.
* Dashboard development.
* Debugging.
* Documentation.

---

## 📂 Project Structure

```text
maternal-health-sdg31/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── analysis.py
│   ├── forecasting.py
│   └── utils.py
│
├── models/
│   └── trained_models/
│
├── api/
│   ├── routes/
│   └── app.py
│
├── dashboard/
│   ├── components/
│   ├── assets/
│   └── app.py
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_ml_forecasting.ipynb
│
├── reports/
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🔄 End-to-End Workflow

1. **Collect** maternal health datasets.
2. **Store** raw datasets securely.
3. **Clean and normalize** the data.
4. **Engineer** analytical features.
5. **Analyze** historical maternal mortality trends.
6. **Calculate** SDG 3.1 progress.
7. **Classify** countries according to their progress.
8. **Train** forecasting models.
9. **Evaluate** model performance using MAE, RMSE, and R².
10. **Forecast** maternal mortality through 2030.
11. **Compare** forecasts against the SDG 3.1 target.
12. **Expose** results through RESTful APIs.
13. **Visualize** insights through the interactive dashboard.
14. **Use IBM Cloud services** for storage, analytics, ML, and governance.
15. **Use IBM Bob** throughout the development workflow.

---

## 🎯 Expected Outcome

The completed platform will provide a unified analytical environment for understanding **where maternal mortality is improving, where progress is insufficient, and which countries may struggle to achieve SDG 3.1 by 2030**.

By combining historical analysis, feature engineering, machine-learning forecasting, REST APIs, interactive visualization, and IBM Cloud technologies, the system aims to transform raw maternal health data into **actionable, data-driven insights for maternal health decision-making**.

---

## 📌 SDG 3.1 Target

> **Reduce the global maternal mortality ratio to less than 70 deaths per 100,000 live births by 2030.**

**Project focus:**
🌍 Global maternal health
📊 Data analytics
🤖 Machine learning
📈 Forecasting
🎯 SDG progress tracking
☁️ IBM Cloud
💻 IBM Bob

This is an internship project
