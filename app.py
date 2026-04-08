import streamlit as st
import pandas as pd

st.title("📊 Data Exploration Tool")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview of Dataset")
    st.write(df.head())
    st.subheader("Dataset Summary")

    st.write("Shape (Rows, Columns):", df.shape)
    st.write("Column Names:", df.columns.tolist())

    st.write("Data Types:")
    st.write(df.dtypes)

    st.subheader("Statistical Summary")
    st.write(df.describe())
        # 🧹 Data Cleaning
    st.subheader("Data Cleaning")

    if st.button("Remove Missing Values"):
        df.dropna(inplace=True)
        st.success("Missing values removed")
        st.write(df)

    if st.button("Remove Duplicates"):
        df.drop_duplicates(inplace=True)
        st.success("Duplicates removed")
        st.write(df)
            # 📊 Data Visualization
    st.subheader("Data Visualization")

    import matplotlib.pyplot as plt
    import seaborn as sns

    # Select column
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

    column = st.selectbox("Select numeric column for histogram", numeric_cols)
    # Histogram
    st.write("Histogram")
    fig, ax = plt.subplots()
    ax.hist(df[column])
    st.pyplot(fig)

    # Heatmap
    st.write("Correlation Heatmap")
    fig, ax = plt.subplots()
    sns.heatmap(df.select_dtypes(include=['number']).corr(), annot=True, ax=ax)
    st.pyplot(fig)
        # 🔍 Filter Data
    st.subheader("Filter Data")

    filter_col = st.selectbox("Select column to filter", df.columns)
    filter_value = st.text_input("Enter value")

    if filter_value:
        filtered_df = df[df[filter_col].astype(str) == filter_value]
        st.write("Filtered Data:")
        st.write(filtered_df)

    # 💾 Download Data
    st.subheader("Download Cleaned Data")

    if st.button("Download Data"):
        df.to_csv("cleaned_data.csv", index=False)
        st.success("File saved as cleaned_data.csv")