import streamlit as st
import numpy as np
import pandas as pd
import requests
st.title("hello,streamlit")
st.write("this is my streamlit")
st.text("lets got started ✅")
name=st.text_input("enter your name  :")
if st.button("greets "):
    st.success(f"hello {name}")


df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)
st.video("https://youtu.be/3VhKsb5y5do?si=K5gN8t4prEMeYpUD")
st.image("https://imageio.forbes.com/specials-images/imageserve/663e595b4509f97fdafb95f5/0x0.jpg?format=jpg&crop=383,383,x1045,y23,safe&height=416&width=416&fit=bounds")
file = st.file_uploader("Upload a CSV", type="csv")

if file:
    df = pd.read_csv(file)

st.sidebar.title("nagivation")
st.sidebar.subheader("about")

st.number_input("enter the marks",min_value=0 ,max_value=100)
st.slider("chode your rating",0,10)
st.text_area("enter 300 word essay")
st.markdown("I am **bold**")
st.code("for i in range(5): print(i)",language="python")
import streamlit as st

st.selectbox("Select your Grade", ["A", "B", "C"])

st.radio("Select your answer", ["hi", "hello", "hieee"])

option = st.radio("Select your option", ["A", "B", "C"])

if option == "A":
    st.write("1 day holiday")
elif option == "B":
    st.write("2 day holiday")
else:
    st.write("Fail")

    
question = st.text_input("Ask Me Anything")

if st.button("Ask AI"):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": question,
            "stream": False,
            "temperature": 0.7
        }
    )

    answer = response.json()["response"]

    st.write(answer)