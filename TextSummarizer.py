import google.generativeai as genai
import streamlit as st
genai.configure(api_key="API KEY HERE")
model=genai.GenerativeModel("gemini-2.5-flash")
prompt=st.text_input("AI TEXT SUMMARIZER 🧑‍💻👩‍💻")
uh =("You are a Text Summarizer.You should generate concise summaries of provided text. ")
if st.button("submit"):
    response = model.generate_content(prompt+uh)
    st.write(response.text)




# py -m pip install streamlit
#py -m pip install google generativeai
