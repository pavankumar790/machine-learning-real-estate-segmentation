# 🏠 Machine Learning-Based Real Estate Customer Segmentation

An end-to-end machine learning project that segments real estate customers into meaningful business groups using **K-Means** and **Hierarchical Clustering**. The project includes data preprocessing, feature engineering, unsupervised learning, cluster interpretation, and an interactive **Streamlit dashboard** for business analysis.

---

## 🚀 Live Demo

🔗 https://machine-learning-real-estate-segmentation-etprv2drdywhp9x2af4j.streamlit.app/

---

## 📌 Project Overview

Real estate companies serve customers with diverse purchasing behaviors. Treating every customer the same limits the effectiveness of marketing campaigns and business strategies.

This project applies **unsupervised machine learning** to identify groups of customers with similar purchasing patterns based on their demographics, property ownership, investment behavior, and financing preferences.

The resulting clusters were interpreted into business-friendly customer segments and presented through an interactive Streamlit dashboard.

---

## 🎯 Objectives

- Perform customer segmentation using Machine Learning
- Discover hidden patterns in customer purchasing behavior
- Build interpretable customer segments for business users
- Develop an interactive analytics dashboard for exploration
- Compare K-Means and Hierarchical Clustering results

---

## 📂 Dataset

The original dataset consists of two tables:

### Clients Table

Contains customer information including:

- Age
- Gender
- Country
- Region
- Customer Type
- Acquisition Purpose
- Loan Status
- Referral Channel
- Satisfaction Score

### Properties Table

Contains property-level information including:

- Property Value
- Floor Area

Property data was aggregated to the customer level before clustering.

---

# ⚙️ Machine Learning Workflow

## 1. Data Preparation

- Aggregated property information using GroupBy
- Created customer-level features
- Joined property information with customer data
- Converted Date of Birth into Age

---

## 2. Feature Engineering

Generated features such as:

- Property Count
- Total Property Value
- Total Floor Area
- Average Property Value
- Average Floor Area

---

## 3. Feature Selection

Removed:

- Client ID
- Client Reference
- Gender
- Country
- Region
- Referral Channel
- Average Property Value
- Average Floor Area

### Why was Country removed?

Approximately **80%** of customers belonged to the USA while the remaining customers were distributed across multiple countries.

Including Country caused the clustering algorithm to primarily separate customers based on geography instead of purchasing behavior.

Country was therefore excluded to obtain meaningful behavioral customer segments.

---

## 4. Feature Scaling

Numerical features were standardized using **StandardScaler** before clustering to ensure equal contribution during distance calculations.

---

## 5. Machine Learning

Algorithms used:

- K-Means Clustering
- Hierarchical Clustering

The **Elbow Method** was used to determine the optimal number of clusters.

Final K-Means model:

- **6 Customer Segments**

---

# 📊 Customer Segments

The final clusters were interpreted into business-friendly customer profiles.

| Cluster | Segment |
|----------|-------------------------------|
| 0 | High-Net-Worth Buyers |
| 1 | Corporate Buyers |
| 2 | Premium Home Buyers |
| 3 | Individual Investment Buyers |
| 4 | Independent Home Buyers (No Loan) |
| 5 | Loan-Assisted Home Buyers |

---

# 📈 Dashboard Features

The Streamlit dashboard includes:

- Customer Segment Explorer
- Segment Summary
- Customer KPIs
- Property Value Analysis
- Floor Area Analysis
- Loan Adoption Analysis
- Acquisition Channel Analysis
- Customer Satisfaction Analysis
- Purchase Purpose Analysis
- Country Filter
- Region Filter
- Statistical warnings for low-sample geographical analysis

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- Streamlit

---

# 📁 Project Structure

```text
machine-learning-real-estate-segmentation
│
├── generated csv/
├── utils/
├── clients.csv
├── properties.csv
├── main.py
├── requirements.txt
└── README.md
```

---

# 💡 Key Business Insights

- Six distinct customer segments were identified.
- High-Net-Worth Buyers contribute a significant share of total property value.
- Corporate Buyers exhibit purchasing behavior different from individual buyers.
- Loan-assisted and independent home buyers display clearly different financing patterns.
- Investment-focused buyers form a separate customer segment from residential buyers.

---

# 📷 Dashboard Preview

> *(Add screenshots here)*

---

# 🔮 Future Improvements

- Apply PCA for visualization.
- Compare additional clustering algorithms.
- Automate cluster interpretation using Large Language Models.
- Deploy as a production-ready analytics platform.
- Support larger real estate datasets.

---

# 👨‍💻 Author

**Pavan Kumar**

GitHub: https://github.com/pavankumar790

---

## ⭐ If you found this project useful, consider giving the repository a star.