
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Data Cleaning Automation", layout="wide")
st.title("Data Cleaning & Reporting Automation")

uploaded = st.file_uploader("Upload a customer CSV", type=["csv"])

if uploaded:
    raw = pd.read_csv(uploaded)
else:
    raw = pd.read_csv("raw_customer_data.csv")

st.subheader("Data Quality Overview")
c1, c2, c3 = st.columns(3)
c1.metric("Total Records", len(raw))
c2.metric("Missing Values", int(raw.isnull().sum().sum()))
c3.metric("Duplicate Rows", int(raw.duplicated().sum()))

clean = raw.drop_duplicates().copy()

for col in ["Gender", "City"]:
    clean[col] = clean[col].astype("string").str.strip().str.title()

clean["Age"] = pd.to_numeric(clean["Age"], errors="coerce")
clean.loc[~clean["Age"].between(18, 100), "Age"] = float("nan")
clean["PurchaseAmount"] = pd.to_numeric(clean["PurchaseAmount"], errors="coerce")
clean.loc[clean["PurchaseAmount"] < 0, "PurchaseAmount"] = float("nan")
clean["PurchaseDate"] = pd.to_datetime(clean["PurchaseDate"], errors="coerce")

clean["Age"] = clean["Age"].fillna(clean["Age"].median())
clean["Gender"] = clean["Gender"].fillna("Unknown")
clean["City"] = clean["City"].fillna("Unknown")
clean["PurchaseAmount"] = clean["PurchaseAmount"].fillna(clean["PurchaseAmount"].median())

st.subheader("Cleaning Results")
a, b, c = st.columns(3)
a.metric("Cleaned Records", len(clean))
b.metric("Duplicates Removed", len(raw) - len(clean))
c.metric("Remaining Missing Values", int(clean.isnull().sum().sum()))

st.subheader("Purchase Analysis")
st.plotly_chart(px.bar(clean, x="City", y="PurchaseAmount",
    color="Gender", title="Purchase Amount by City"), use_container_width=True)

st.plotly_chart(px.histogram(clean, x="Age",
    title="Customer Age Distribution"), use_container_width=True)

st.subheader("Cleaned Dataset")
st.dataframe(clean, use_container_width=True)

st.download_button("Download Cleaned CSV",
    clean.to_csv(index=False), "cleaned_customer_data.csv")

summary = pd.DataFrame({
    "Metric": ["Original Rows", "Cleaned Rows", "Duplicates Removed",
               "Missing Values Before", "Missing Values After"],
    "Value": [len(raw), len(clean), len(raw)-len(clean),
              int(raw.isnull().sum().sum()), int(clean.isnull().sum().sum())]
})

st.subheader("Automated Cleaning Report")
st.dataframe(summary, use_container_width=True)
st.download_button("Download Cleaning Report",
    summary.to_csv(index=False), "cleaning_summary.csv")
