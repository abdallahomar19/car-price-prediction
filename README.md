# Used Car Price Prediction

A Machine Learning web application that predicts the selling price of used cars based on brand, model year, kilometers driven, fuel type, transmission, seller type, and ownership history.

## Live Demo
- Deployed App: [Add your Streamlit Cloud URL here after deployment]

## Dataset
- **Vehicle Dataset from CarDekho** (`CAR DETAILS FROM CAR DEKHO.csv`)
- Source: [Kaggle Dataset](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho)

## Project Pipeline
- Data cleaning (removing duplicates and top 1% extreme outliers)
- Feature engineering (`brand` extraction and `car_age = 2026 - year`)
- Preprocessing with `ColumnTransformer` (`StandardScaler` + `OneHotEncoder`)
- Model comparison (`Linear Regression` baseline vs `Random Forest` vs `Tuned XGBoost`)
- Evaluation using **MAE**, **RMSE**, and **R²**

## Run Locally
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd car_price_project
```
2. Install dependencies:
   pip install -r requirements.txt
3. Run the Streamlit app:
   streamlit run app.py

## Contributions
- **Solo Developer ([Abdallah omar]):** Data exploration, preprocessing, feature engineering, model training & tuning, Streamlit interface, and deployment.