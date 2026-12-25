import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier


@st.cache_data
def load_data():
    iris = load_iris()

    df = pd.DataFrame(
        iris.data,
        columns=iris.feature_names
    )

    df["species"] = iris.target

    return df, iris.target_names


# Load dataset
df, target_name = load_data()


# Create and train model
model = RandomForestClassifier()
model.fit(
    df.iloc[:, :-1],
    df["species"]
)


# Sidebar
st.sidebar.title("Input Features")

Sepal_length = st.sidebar.slider(
    "Sepal length",
    float(df["sepal length (cm)"].min()),
    float(df["sepal length (cm)"].max())
)

Sepal_width = st.sidebar.slider(
    "Sepal width",
    float(df["sepal width (cm)"].min()),
    float(df["sepal width (cm)"].max())
)

Petal_length = st.sidebar.slider(
    "Petal length",
    float(df["petal length (cm)"].min()),
    float(df["petal length (cm)"].max())
)

Petal_width = st.sidebar.slider(
    "Petal width",
    float(df["petal width (cm)"].min()),
    float(df["petal width (cm)"].max())
)


# User input
input_data = [[
    Sepal_length,
    Sepal_width,
    Petal_length,
    Petal_width
]]


# Prediction
prediction = model.predict(input_data)

predicted_species = target_name[prediction[0]]


# Display result
st.title("Iris Flower Prediction")

st.write("Prediction")
st.write(
    f"The predicted species is: **{predicted_species}**"
)