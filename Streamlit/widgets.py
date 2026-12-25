import streamlit as st  
import pandas as pd 

st.title("Streamlit Text Input")

name=st.text_input("Enter your name")

age=st.slider("Select your age:",0,100,25)

st.write(f"Your age is {age}.")

options = ["python","JAva","c++","JavaScript"]
choice = st.selectbox("Choose your favorite language:",options)
st.write(f"You selected {choice}.")


if name:
    st.write(f"Hello,{name}")


data ={
    "Name":["John","Jane","Jake","Jill"],
    "Age":[28,30,90,60],
    "City":["New York","Los Angeles","Chicago","Houston"]  
}    


df=pd.DataFrame(data)
df.to_csv("Sampledata.csv")
st.write(df)

uploader_file=st.file_uploader("Choose a CSV file",type="csv")

if uploader_file is not None:
    df=pd.read_csv(uploader_file)
    st.write(df)