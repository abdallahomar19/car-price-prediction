import pandas as pd

CURRENT_YEAR = 2026


def preprocess_input(brand: str, model_year: int, km_driven: int, fuel: str, seller_type: str, transmission: str, owner: str) -> pd.DataFrame:
    car_age = CURRENT_YEAR - int(model_year)
    data = pd.DataFrame([{
        "km_driven": int(km_driven),
        "car_age": car_age,
        "brand": brand,
        "fuel": fuel,
        "seller_type": seller_type,
        "transmission": transmission,
        "owner": owner
    }])
    return data