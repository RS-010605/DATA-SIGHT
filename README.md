# 🚀 DATA SIGHT – Smart Data Analytics & Prediction Platform

**Turn raw data into meaningful insights and predictions.**

DATA SIGHT is a Python-based data analytics platform built with Streamlit. It helps users explore datasets, understand patterns, identify data-quality issues, visualize important metrics, compare machine learning models, and forecast future trends.

Instead of manually analyzing spreadsheets, users can upload their datasets and use an interactive dashboard to understand what their data is telling them.

---

## 📌 What is DATA SIGHT?

DATA SIGHT transforms raw datasets into understandable information.

It is designed to help users answer important questions:

- What is happening in my data?
- Which metrics are performing well or poorly?
- Are there missing values, duplicate records, or invalid data?
- What patterns and relationships exist between different variables?
- Which machine learning model performs best on the selected data?
- What could happen in the future based on historical trends?

The platform combines data processing, statistical analysis, interactive visualization, machine learning, and forecasting in one application.

---

## ✨ Key Features

### 🔐 1. User Authentication

DATA SIGHT provides a login and signup interface.

- Create a user account.
- Securely hash new passwords.
- Log in and log out.
- Change your account password.
- Migrate existing plaintext passwords to hashed passwords upon successful login.

### 📊 2. Interactive Dashboard

Get an overview of your uploaded dataset through an interactive dashboard.

The dashboard can display:

- Total number of records.
- Total number of columns.
- Total requests and errors when those metrics exist.
- Overall error rate when request and error data are available.
- Total recorded cost.
- Median service-level p95 latency.
- Statistical summaries.
- Dataset previews.
- Service-wise record distribution.

The dashboard automatically adapts to the available columns in your dataset.

### 📈 3. Data Analytics & Visualization

Explore your dataset through interactive Plotly visualizations.

Available analysis includes:

- Histogram: Understand the distribution of numerical values.
- Box Plot: Identify potential outliers.
- Bar Charts: Compare metrics across categories.
- Line Charts: Understand changes over time.
- Service-wise Analysis: Compare performance between services.
- Error Rate Analysis: Understand errors relative to total requests.

These visualizations help users identify trends, unusual values, and relationships in their data.

### 🧹 4. Data Quality Analysis

Understand the quality and reliability of your uploaded dataset before performing analysis.

DATA SIGHT identifies:

- Missing values.
- Duplicate records.
- Negative cost values.
- Invalid numeric values.
- Dataset structure and statistical summaries.

Users can choose whether to remove exact duplicate rows and exclude negative cost records from their analysis.

### 🤖 5. Machine Learning Model Lab

Experiment with different regression algorithms and compare their performance.

Supported models:

**Linear Regression**
- Studies the relationship between one input feature and a target variable.
- Helps understand simple linear trends.

**Multiple Linear Regression**
- Uses multiple input features to predict one target variable.
- Helps analyze how several variables relate to an outcome.

**Polynomial Regression**
- Models nonlinear relationships using polynomial features.
- Helps capture curved patterns in data.

Users can dynamically select input features (X) and a target variable (y).

Model performance is evaluated using:

| Metric | What it explains |
|---|---|
| R² Score | How well the model explains variation in the target |
| MAE | Average absolute prediction error |
| RMSE | Prediction error with greater penalty for large errors |

The platform compares model results and identifies the best-performing model among the tested algorithms based on R² score.

### 🔮 6. Future Trend Forecasting

Use historical date-based data to estimate future values.

Users can:

- Select a numerical metric.
- Choose a prediction period of 1–30 days.
- View predicted future values.
- Compare historical observations with future predictions.
- Visualize actual and predicted trends on an interactive chart.

DATA SIGHT currently uses Linear Regression for basic trend forecasting.

Forecasts are estimates based on historical trends, not guaranteed future outcomes.

### 👤 7. User Profile Management

Manage your account through the Profile section.

- View your username.
- Change your password.
- Verify your current password before updating it.

---

## 🧠 How DATA SIGHT Works

The platform follows a straightforward data analysis workflow:

1. **Upload Dataset:** Upload a CSV or JSON file.
2. **Data Processing:** Read the dataset and normalize column names.
3. **Data Cleaning:** Handle duplicate records and optionally exclude invalid cost records.
4. **Data Exploration:** Examine dataset structure, missing values, and statistical summaries.
5. **Visualization:** Generate charts to understand patterns and relationships.
6. **Model Training:** Select numerical features and a target variable to train regression models.
7. **Model Evaluation:** Compare models using R², MAE, and RMSE.
8. **Forecasting:** Use historical date-based measurements to estimate future trends.

---

## 📂 Supported Dataset Formats

DATA SIGHT currently supports:

- CSV (`.csv`)
- JSON (`.json`)

### Example Dataset

A service-usage dataset might contain:

| date | service | region | requests | errors | p95_ms | cost_usd |
|---|---|---|---:|---:|---:|---:|
| 2026-10-01 | auth-api | ap-south-1 | 179502 | 263 | 89 | 39.13 |
| 2026-10-01 | payments-api | ap-south-1 | 96720 | 434 | 193 | 98.34 |
| 2026-10-01 | search | ap-southeast-1 | 283862 | 2192 | 225 | 136.74 |

With this type of dataset, DATA SIGHT can help users understand:

- Which services receive the most requests?
- Which services have higher error rates?
- How does service latency vary?
- How much is being spent on infrastructure?
- How are these metrics changing over time?
- What are the estimated future trends?

**Note:** The service-usage dataset is an example. The platform also supports other datasets containing suitable numerical columns. Machine learning and forecasting require their respective input columns and sufficient valid records.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data loading, processing and manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive data visualizations |
| Scikit-learn | Machine learning and model evaluation |
| JSON | User data storage |

---

## 📁 Project Structure

```text
DATA-SIGHT/
│
├── app.py
├── users.json
├── requirements.txt
├── README.md
└── service-usage.json
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd DATA-SIGHT
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install streamlit pandas numpy plotly scikit-learn
```

### 5. Run the Application

```bash
streamlit run app.py
```

### 6. Open in Browser

```text
http://localhost:8501
```

---

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
numpy
plotly
scikit-learn
```

---

## ⚠️ Current Limitations

- Regression models currently support numerical input features and numerical targets.
- Model comparison uses a single train/test split rather than cross-validation.
- Forecasting currently uses a basic linear trend model.
- Forecasting does not currently model seasonality or sudden changes.
- The current user database uses local JSON file storage and is not designed for concurrent production use.
- The application does not currently provide persistent report exports or downloadable trained models.

---

## 🔮 Future Improvements

Potential future enhancements include:

- Advanced time-series forecasting.
- Classification algorithms.
- Automated data cleaning recommendations.
- Correlation analysis and feature importance.
- Downloadable PDF and CSV reports.
- Exporting trained machine learning models.
- More advanced anomaly detection.
- Database-backed authentication.
- Cloud deployment and scalable storage.
- AI-powered natural-language data insights.

---

## 🎯 Project Objective

The main objective of DATA SIGHT is to make data analytics and predictive modeling more accessible through a simple, interactive interface.

It brings together data exploration, visualization, machine learning, and forecasting so users can move from raw datasets to meaningful, data-driven understanding without needing to write individual analysis scripts.

---

## 👨‍💻 Author

**Ramchandra Vishwakarma**

Full-Stack Development | Data Analytics | Machine Learning

---

⭐ If you find DATA SIGHT useful, consider giving this repository a star!
