import streamlit as st

st.title("💎 Diamond Dynamics")

st.sidebar.header("Input Attributes")
carat = st.sidebar.number_input("Carat", 0.1, 5.0, 1.0)
cut = st.sidebar.selectbox("Cut", ["Fair", "Good", "Very Good", "Premium", "Ideal"])
color = st.sidebar.selectbox("Color", ["D", "E", "F", "G", "H", "I", "J"])
clarity = st.sidebar.selectbox("Clarity", ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"])

if st.button("Predict Price"):
    st.write("Predicted Price: [Placeholder]")

if st.button("Predict Cluster"):
    st.write("Cluster: [Placeholder]")
