# 📦 Import Libraries
import streamlit as st
import pandas as pd
import pickle

# 🧠 Load Preprocessed Data and Similarity Matrix
# These should be in your root folder or specify correct path
df = pd.read_csv('cleaned_retail_data.csv')  # Must include 'Description' column
with open('item_similarity.pkl', 'rb') as f:
    item_similarity = pickle.load(f)

# 📌 Get unique product list for selection
product_list = sorted(df['Description'].dropna().unique())

# 🎨 Streamlit App UI
st.title("🎯 Product Recommendation System")
st.markdown("Select a product and get **top 5 similar product recommendations** based on customer behavior.")

# 🔍 Product Selection Input
product_input = st.selectbox("📦 Choose a product:", product_list)

# 🔘 Button to trigger recommendation
if st.button("Get Recommendations"):
    if product_input in item_similarity.index:
        # 📊 Fetch top 5 similar products (excluding the product itself)
        similar_items = item_similarity[product_input].sort_values(ascending=False)[1:6]

        # 🧾 Display recommendations nicely
        st.subheader("🔁 Recommended Products:")
        for i, (item, score) in enumerate(similar_items.items(), 1):
            st.markdown(
                f"""
                <div style="padding: 10px; background-color: #f9f9fa; border-left: 4px solid #4CAF50;
                            border-radius: 5px; margin-bottom: 10px;">
                    <b>{i}. {item}</b><br>
                    <span style="color: #666;">Similarity Score: <code>{score:.2f}</code></span>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.warning("🚫 Product not found in the similarity matrix.")
