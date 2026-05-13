import pickle
import streamlit as st
import numpy as np

st.title("Flower Classification App")

with open("model.pkl", "rb") as f:
    lr_model = pickle.load(f)

sl = st.slider("Insert a sepal length: ", 0, 100, 25) 
sw = st.slider("Insert a sepal width: ", 0, 100, 25)
pl = st.slider("Insert a petal length: ", 0, 100, 25)
pw = st.slider("Insert a petal width: ", 0, 100, 25)

if st.button("Predict"):
    pred = lr_model.predict(np.array([[sl, sw, pl, pw]]))
    st.write(f"The Flower is: ", pred[0])