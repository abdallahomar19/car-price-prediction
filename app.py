import streamlit as st
from model.preprocess import preprocess_input
from model.predict import inference, get_metadata

st.set_page_config(page_title="Car Price Predictor", page_icon="🚗", layout="centered")

st.title("Used Car Price Prediction")
st.write("Enter the car details below to estimate its selling price.")

metadata = get_metadata()

col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox("Brand", metadata["brands"])
    model_year = st.slider("Model Year", min_value=1990, max_value=2026, value=2016)
    km_driven = st.number_input("Kilometers Driven", min_value=0, max_value=500000, value=50000, step=1000)
    fuel = st.selectbox("Fuel Type", metadata["fuels"])

with col2:
    transmission = st.selectbox("Transmission", metadata["transmissions"])
    seller_type = st.selectbox("Seller Type", metadata["seller_types"])
    owner = st.selectbox("Owner", metadata["owners"])

if st.button("Predict Price", type="primary", use_container_width=True):
    processed_data = preprocess_input(
        brand=brand,
        model_year=model_year,
        km_driven=km_driven,
        fuel=fuel,
        seller_type=seller_type,
        transmission=transmission,
        owner=owner
    )
    predicted_price = inference(processed_data)
    mae = metadata["test_mae"]
    low_est = max(0.0, predicted_price - mae)
    high_est = predicted_price + mae

    st.success(f"Estimated Selling Price: {predicted_price:,.0f}")
    st.info(f"Expected Price Range (± MAE): {low_est:,.0f} - {high_est:,.0f}")