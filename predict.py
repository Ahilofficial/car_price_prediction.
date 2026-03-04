import streamlit as st
from sklearn.linear_model import LinearRegression

@st.cache_resource
def train_model(car_df):

    X = car_df.iloc[:, :-1]
    y = car_df["price"]

    model = LinearRegression()
    model.fit(X, y)

    return model

def app(car_df):

    st.title("💰 Predict Car Price")

    model = train_model(car_df)

    car_width = st.slider(
        "Car Width",
        float(car_df.carwidth.min()),
        float(car_df.carwidth.max())
    )

    engine_size = st.slider(
        "Engine Size",
        int(car_df.enginesize.min()),
        int(car_df.enginesize.max())
    )

    horsepower = st.slider(
        "Horsepower",
        int(car_df.horsepower.min()),
        int(car_df.horsepower.max())
    )

    drivewheel = st.radio("Forward Drive Wheel?", ["Yes","No"])
    drivewheel = 1 if drivewheel=="Yes" else 0

    buick = st.radio("Manufactured by Buick?", ["Yes","No"])
    buick = 1 if buick=="Yes" else 0

    if st.button("Predict Price"):

        prediction = model.predict([[
            car_width,
            engine_size,
            horsepower,
            drivewheel,
            buick
        ]])[0]

        st.success(f"Predicted Price: ${prediction:,.0f}")
