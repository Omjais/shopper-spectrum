import streamlit as st
import pickle
import numpy as np

st.title("👥 Customer Segmentation")

# Load model and scaler
@st.cache_resource
def load_model_scaler():
    with open("kmeans_model_k4.pkl", "rb") as f:
        model = pickle.load(f)
    with open("rfm_scaler.pkl", "rb") as f:
        scaler = pickle.load(f)
    return model, scaler

model, scaler = load_model_scaler()

# Input fields
recency = st.number_input("📆 Recency (days)", min_value=0)
frequency = st.number_input("🔁 Frequency (purchases)", min_value=0)
monetary = st.number_input("💰 Monetary (spend in £)", min_value=0.0)

segment_map = {
    0: 'Ocassional',
    1: 'At risk',
    2: 'High Value',
    3: 'Regular'
}

if st.button("Predict Segment"):
    user_data = np.array([[recency, frequency, monetary]])
    scaled = scaler.transform(user_data)
    cluster = model.predict(scaled)[0]
    segment = segment_map.get(cluster, "Unknown")
    st.success(f"🎯 Predicted Segment: **{segment}**")
