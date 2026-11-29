# 🎬 Netflix Content Distribution Analysis

<p align="center">
  <b>End-to-End Data Science & Machine Learning Project</b>
</p>

<p align="center">
  <a href="https://netflix-content-distribution-analysis-jvmpukubdmehspuxqie6tb.streamlit.app/">🚀 Live Dashboard</a> |
  <a href="https://github.com/Dhana-web-coder/netflix-content-distribution-analysis">💻 GitHub Repository</a>
</p>

---

## 📌 Project Overview

Netflix Content Distribution Analysis is an end-to-end Data Science project developed using Python, Machine Learning, and Streamlit.

The main objective of this project is to analyze Netflix Movies and TV Shows, understand content distribution patterns, identify popular genres, explore release trends, and generate meaningful business insights.

An interactive Streamlit dashboard is developed to visualize the analysis and provide Machine Learning-based content type predictions.

## 🔗 Project Links

Explore the Netflix Content Distribution Analysis project through the links below:

### 💻 GitHub Repository
Access the complete source code, project files, dataset, and machine learning implementation.

👉 [**View GitHub Repository**](https://github.com/Dhana-web-coder/netflix-content-distribution-analysis)

### 🚀 Live Dashboard
Explore the interactive Netflix Content Distribution Analysis dashboard, featuring content analytics, trend analysis, business insights, and machine learning predictions.

👉 [**Launch Live Dashboard**](https://netflix-content-distribution-analysis-jvmpukubdmehspuxqie6tb.streamlit.app/)

---

<p align="center">
  <b>Explore the Code | Analyze the Data | Discover Insights</b>
</p>
## 🎯 Project Objectives

- Analyze Netflix Movies and TV Shows.
- Understand content distribution patterns.
- Identify popular genres and countries.
- Analyze year-wise content release trends.
- Explore business insights from Netflix data.
- Build Machine Learning classification models.
- Develop an interactive analytics dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Cleaning and Manipulation |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Plotly | Interactive Visualizations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text Feature Extraction |
| Cosine Similarity | Content Recommendation |
| Streamlit | Interactive Dashboard |
| Joblib | Model Saving and Loading |

## 📊 Dashboard Features

### 1. Overview
- Total Netflix content analysis
- Movies and TV Shows distribution
- Key performance indicators
- Content summary

### 2. Content Analytics
- Genre distribution
- Country-wise content analysis
- Movies vs TV Shows comparison
- Content category insights

### 3. Trend Analysis
- Year-wise content trends
- Release year analysis
- Content growth patterns
- Future trend forecasting

### 4. Business Insights
- Popular content categories
- Genre-based insights
- Country-wise distribution
- Business recommendations

### 5. Machine Learning Prediction
- Random Forest classification
- Logistic Regression classification
- Movie vs TV Show prediction
- Prediction confidence display
- Downloadable prediction report

## 🤖 Machine Learning Models

This project implements two classification algorithms:

**1. Logistic Regression**
- Supervised Machine Learning algorithm
- Used for content type classification

**2. Random Forest Classifier**
- Ensemble Machine Learning algorithm
- Used for content type prediction

**Model Performance (Initial Results)**

| Model | Reported Accuracy |
|---|---:|
| Logistic Regression | 99.72% |
| Random Forest | 99.89% |

**Note:** These are initial reported accuracy results. Further validation is required because duration-related features may reveal the target class (Movie or TV Show). Independent test evaluation and data leakage checks are necessary before treating these scores as reliable model performance.

## 📈 Dataset Information

The cleaned Netflix dataset contains:

| Metric | Value |
|---|---:|
| Total Records | 8,790 |
| Movies | 6,126 |
| TV Shows | 2,664 |
| Average Movie Duration | 99.58 minutes |
| Average TV Show Seasons | 1.75 |

## 📁 Project Structure

```text
netflix-content-distribution-analysis/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   └── netflix_cleaned.csv
│
└── models/
    ├── README.md
    ├── logistic_regression_model.pkl
    └── random_forest_model.pkl
```
## 👩‍💻 GitHub Portfolio

Explore all my Data Analytics, Python, SQL, and Machine Learning projects.

[🚀 Explore My GitHub Portfolio](https://github.com/Dhana-web-coder)

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Dhana-web-coder/netflix-content-distribution-analysis.git
```

### Step 2: Navigate to Project Folder

```bash
cd netflix-content-distribution-analysis
```

### Step 3: Create Virtual Environment

```bash
python -m venv env
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
env\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 📦 Requirements

The project uses the following Python libraries:

- streamlit
- pandas
- numpy
- scikit-learn
- joblib
- plotly
- matplotlib

## 🔮 Future Improvements

- Improve Machine Learning model validation.
- Add more advanced recommendation techniques.
- Enhance prediction accuracy using leakage-free features.
- Add more interactive visualizations.
- Integrate regularly updated content datasets.
- Improve dashboard performance and user experience.



Data Science | Python | Machine Learning | Data Analytics
