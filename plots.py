import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def app(car_df):

    st.title("📈 Data Visualisation")

    feature = st.selectbox(
        "Select Feature",
        ('carwidth','enginesize','horsepower')
    )

    st.subheader(f"{feature} vs Price")

    fig, ax = plt.subplots()

    sns.scatterplot(
        x=feature,
        y="price",
        data=car_df,
        ax=ax
    )

    st.pyplot(fig)

    st.subheader("Correlation Heatmap")

    fig2, ax2 = plt.subplots(figsize=(8,6))
    sns.heatmap(car_df.corr(), annot=True, ax=ax2)

    st.pyplot(fig2)
