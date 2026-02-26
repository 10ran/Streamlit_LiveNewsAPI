import streamlit as st
import requests

st.set_page_config(page_title="News App", layout="wide")
st.title("Live News")

API_KEY = "pub_cda2c9c741444097b89774d44d56eaf7"

url = f"https://newsdata.io/api/1/latest?apikey={API_KEY}&language=en"

response = requests.get(url)
data = response.json()

if data["status"] == "success":
    articles = data["results"]

    for article in articles:
        st.subheader(article.get("title", "No title"))
        st.write(article.get("description", "No description"))
        st.write(f" Published: {article.get('pubDate', 'N/A')}")
        st.write(f" Source: {article.get('source_id', 'N/A')}")
        st.markdown("---")
else:
    st.error(data)