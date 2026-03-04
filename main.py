import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# ---------- LOAD DATA ----------

words_dict = {"two":2,"three":3,"four":4,"five":5,"six":6,"eight":8,"twelve":12}

def num_map(series):
    return series.map(words_dict)

@st.cache_data
def load_data():
    cars_df = pd.read_csv("car-prices.csv")

    car_companies = cars_df['CarName'].apply(lambda x: x.split(" ")[0])
    cars_df['car_company'] = car_companies

    cars_df['car_company'].replace({
        "vw":"volkswagen",
        "vokswagen":"volkswagen",
        "porcshce":"porsche",
        "toyouta":"toyota",
        "Nissan":"nissan",
        "maxda":"mazda"
    }, inplace=True)

    cars_df[['cylindernumber','doornumber']] = \
        cars_df[['cylindernumber','doornumber']].apply(num_map)

    cars_categorical = cars_df.select_dtypes(include="object")
    cars_df = pd.get_dummies(cars_df, drop_first=True)

    final_columns = [
        'carwidth',
        'enginesize',
        'horsepower',
        'drivewheel_fwd',
        'car_company_buick',
        'price'
    ]

    return cars_df[final_columns]

final_cars_df = load_data()

# ---------- IMPORT PAGES ----------
import home
import data
import plots
import predict

pages = {
    "Home": home,
    "View Data": data,
    "Visualise Data": plots,
    "Predict": predict
}

st.sidebar.title("Navigation")

choice = st.sidebar.radio("Go to", list(pages.keys()))

if choice == "Home":
    pages[choice].app()
else:
    pages[choice].app(final_cars_df)
