import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model_mlbb.joblib")

st.title("MLBB Classification")
kill = st.slider("Jumlah kill",0,20)
assist = st.slider("Jumlah assist",0,20)
death = st.slider("Jumlah death",0,20)
turret = st.slider("Jumlah turret",0,20)

if st.button("Predict"):
	data_baru = pd.DataFrame([[kill,assist,death,turret]],columns=["kill","assist","death","turret"])
	st.success(f"Hail Prediksi : {model.predict(data_baru)[0]}")
st.balloons()