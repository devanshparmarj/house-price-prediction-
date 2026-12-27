import json
import os
from pathlib import Path

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
data = json.loads((Path(__file__).parent / "defaults.json").read_text())

st.title("🏠 House Price Predictor")
st.caption("Trained on Ames, Iowa data. Other features use typical values.")

def number(label, key, low, high):
    return st.number_input(label, low, high, int(data[key]))

def choice(label, key, options):
    return st.selectbox(label, options, index=options.index(data[key]))

left, right = st.columns(2)

with left:
    data["OverallQual"] = st.slider("Overall quality", 1, 10, int(data["OverallQual"]))
    data["GrLivArea"] = number("Living area (sq ft)", "GrLivArea", 300, 6000)
    data["TotalBsmtSF"] = number("Basement area (sq ft)", "TotalBsmtSF", 0, 6500)
    data["LotArea"] = number("Lot area (sq ft)", "LotArea", 1000, 220000)
    data["YearBuilt"] = number("Year built", "YearBuilt", 1872, 2010)
    data["YearRemodAdd"] = number("Year remodelled", "YearRemodAdd", 1950, 2010)

with right:
    data["GarageCars"] = number("Garage (cars)", "GarageCars", 0, 4)
    data["FullBath"] = number("Full bathrooms", "FullBath", 0, 3)
    data["BedroomAbvGr"] = number("Bedrooms", "BedroomAbvGr", 0, 8)
    data["KitchenQual"] = choice("Kitchen quality", "KitchenQual", ["Ex", "Gd", "TA", "Fa"])
    data["Neighborhood"] = choice("Neighborhood", "Neighborhood", [
        "Blmngtn", "Blueste", "BrDale", "BrkSide", "ClearCr", "CollgCr",
        "Crawfor", "Edwards", "Gilbert", "IDOTRR", "MeadowV", "Mitchel",
        "NAmes", "NoRidge", "NPkVill", "NridgHt", "NWAmes", "OldTown",
        "SWISU", "Sawyer", "SawyerW", "Somerst", "StoneBr", "Timber", "Veenker"])

if st.button("Predict price"):
    data["YearRemodAdd"] = max(data["YearRemodAdd"], data["YearBuilt"])
    try:
        with st.spinner("Predicting..."):
            response = requests.post(f"{API_URL}/predict", json={"features": data}, timeout=90)
        response.raise_for_status()
        st.success(f"Estimated price: ${response.json()['predicted_price']:,.0f}")
    except requests.RequestException as error:
        st.error(f"Could not get a prediction: {error}")