🛍️ Shopper Spectrum: Customer Segmentation & Product Recommendation
📌 Project Overview

This project focuses on customer segmentation and product recommendation in an e-commerce setting.
Using RFM Analysis (Recency, Frequency, Monetary) and KMeans clustering, we segment customers into meaningful groups.
Additionally, an item-based collaborative filtering model provides personalized product recommendations.
The entire system is deployed as an interactive Streamlit web application.

🎯 Objectives

Customer Segmentation: Identify groups such as High-Value, Regular, Occasional, and At-Risk.

Product Recommendation: Suggest similar items based on purchase patterns.

Business Impact: Improve customer retention and increase revenue with targeted marketing & personalization.

⚙️ Tech Stack

Programming: Python

Libraries: Pandas, NumPy, Scikit-learn, Seaborn, Matplotlib, Streamlit

ML Models: KMeans (RFM Clustering), Collaborative Filtering (Item Similarity)

Visualization: 2D & 3D Plots, Heatmaps, Distribution Charts

📊 Approach
1️⃣ Data Preprocessing

Converted InvoiceDate to datetime.

Cleaned dataset (removed cancellations, nulls, and invalid entries).

Created TransactionAmount = Quantity × UnitPrice.

2️⃣ RFM Analysis

Recency: Days since last purchase

Frequency: Number of unique transactions

Monetary: Total spend per customer

3️⃣ Customer Segmentation

Standardized RFM features with StandardScaler / MinMaxScaler.

Applied KMeans clustering (k=4) after Elbow Method & Silhouette Score evaluation.

Cluster Profiles:

High-Value – Recent, frequent, and high spenders

Regular – Active but moderate spenders

Occasional – Purchase sometimes, low engagement

At-Risk – Long inactive, low spend

4️⃣ Product Recommendation

Built item-based collaborative filtering using cosine similarity.

Generates top 5 similar products for any given product.

5️⃣ Streamlit App

Module 1: Product Recommendation

Module 2: Customer Segmentation (Cluster Prediction)

Multi-page navigation with interactive UI.

🚀 Results

Silhouette Score (K=4): 0.6162 (good clustering separation)

Clear customer segments identified for targeted marketing.

Personalized product recommendations improve cross-selling.

🎥 Demo

👉 (Add your Streamlit Cloud link or video link here if available)

📂 Repository Structure
📦 shopper-spectrum
 ┣ 📂 app/                   # Streamlit app
 ┃ ┣ 📂 pages/               # Separate modules (segmentation & recommendation)
 ┃ ┗ app.py                  # Main home page
 ┣ 📂 notebooks/             # Jupyter notebooks for EDA & modeling
 ┣ 📂 models/                # Pickled models (KMeans, Scaler, Similarity Matrix)
 ┣ 📄 cleaned_retail_data.csv # Processed dataset
 ┣ 📄 README.md               # Project Documentation
 ┗ 📄 requirements.txt        # Dependencies

📈 Business Impact

🎯 Enables targeted campaigns (e.g., discounts for “At-Risk” customers).

📦 Boosts cross-selling & upselling via product recommendations.

💰 Increases customer retention and revenue.

🛠️ How to Run

Clone the repo:

git clone https://github.com/your-username/shopper-spectrum.git
cd shopper-spectrum


Install dependencies:

pip install -r requirements.txt


Run the Streamlit app:

streamlit run app/app.py

📌 Future Work

Incorporate Deep Learning models for recommendations.

Deploy using Docker + Cloud (AWS/GCP).

Real-time dashboards for customer analytics.
