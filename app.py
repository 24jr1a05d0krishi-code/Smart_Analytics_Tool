import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Smart Analytics Tool")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Missing Values Analysis")
    st.write(df.isnull().sum())

    st.subheader("Statistical Summary")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include='number').columns

    if len(numeric_cols) > 0:

        st.subheader("Histogram")

        col = st.selectbox(
            "Select Column",
            numeric_cols
        )

        fig1 = px.histogram(
            df,
            x=col
        )

        st.plotly_chart(fig1)

        st.subheader("Box Plot")

        fig2 = px.box(
            df,
            y=col
        )

        st.plotly_chart(fig2)

        st.subheader("Scatter Plot")

        if len(numeric_cols) >= 2:

            x_col = st.selectbox(
                "X Axis",
                numeric_cols,
                key="x"
            )

            y_col = st.selectbox(
                "Y Axis",
                numeric_cols,
                key="y"
            )

            fig3 = px.scatter(
                df,
                x=x_col,
                y=y_col
            )

            st.plotly_chart(fig3)

else:
    st.info("Please upload a CSV file.")