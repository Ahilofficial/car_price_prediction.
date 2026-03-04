import streamlit as st

def app(car_df):

    st.title("📊 View Dataset")

    with st.expander("View Full Dataset"):
        st.dataframe(car_df)

    if st.checkbox("Show Summary Statistics"):
        st.dataframe(car_df.describe())

    col1, col2 = st.columns(2)

    with col1:
        if st.checkbox("Show Column Names"):
            st.write(list(car_df.columns))

    with col2:
        column = st.selectbox("Select Column", car_df.columns)
        st.write(car_df[column])
